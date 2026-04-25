# 🏗️ Django + Power BI Architecture Overview

## System Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                     CLIENT BROWSER                               │
│  (http://localhost:8000)                                          │
│  ├─ Form Input: Wake-up, Steps, Meals, Sleep                    │
│  └─ Power BI Dashboard Display (optional)                        │
└────────────────────────┬────────────────────────────────────────┘
                         │ HTTP Requests (AJAX)
                         │ CSRF Token-protected
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│                  DJANGO WEB SERVER                               │
│  (localhost:8000)                                                 │
│                                                                   │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │  URL ROUTING (routine_anomaly/urls.py)                   │   │
│  │  ├─ / ────────────────────► home()                       │   │
│  │  ├─ /api/predict/ ────────► predict()                    │   │
│  │  └─ /api/powerbi-token/ ─► get_powerbi_token()         │   │
│  └──────────────────┬─────────────────────────────────────┘   │
│                     │                                            │
│  ┌──────────────────▼──────────┐  ┌──────────────────────────┐  │
│  │  PREDICTIONS APP             │  │  DJANGO FEATURES         │  │
│  │  (predictions/)              │  │  ├─ Admin (@/admin/)     │  │
│  │                              │  │  ├─ Auth System          │  │
│  │  views.py                    │  │  ├─ Middleware (CSRF)    │  │
│  │  ├─ home()                   │  │  └─ ORM (for DB)         │  │
│  │  ├─ predict()                │  │                          │  │
│  │  └─ get_powerbi_token()      │  └──────────────────────────┘  │
│  │                              │                                 │
│  │  powerbi_utils.py ◄─────────┼──────────────────────────────┐  │
│  │  ├─ get_access_token()       │  To Azure AD               │  │
│  │  ├─ get_powerbi_embed_token()│                            │  │
│  │  └─ generate_powerbi_config()│                            │  │
│  └──────────────────┬───────────┘                            │  │
│                     │                                       │  │
│     ┌───────────────▼──────────────────┐                 │  │
│     │  ANOMALY DETECTION MODULE        │                 │  │
│     │  (anomaly_detection.py)          │                 │  │
│     │                                  │                 │  │
│     │  detect_anomaly()                │                 │  │
│     │  ├─ Load anomaly_model.pkl       │                 │  │
│     │  ├─ Check data against model     │                 │  │
│     │  └─ Return status + reasons      │                 │  │
│     └──────────┬───────────────────────┘                 │  │
│                │                                       │  │
└────────────────┼───────────────────────────────────────┼──┼───┘
                 │                                       │  │
                 ▼                                       ▼  │
         ┌──────────────┐                          ┌──────▼──┐
         │  ML Model    │                          │ Azure   │
         │              │                          │ AD      │
         │ anomaly_     │                          │ OAuth   │
         │ model.pkl    │                          │ Token   │
         └──────────────┘                          └─────────┘
                 ▲
                 │ (Recreated with)
                 │
         ┌──────────────┐
         │   Dataset    │
         │              │
         │ dataset.csv  │
         │ (Training)   │
         └──────────────┘
                 ▲
                 │ (Processed by)
                 │
         ┌──────────────────┐
         │ train_model.py   │
         │ (Isolation       │
         │  Forest)         │
         └──────────────────┘
```

---

## Technology Stack

```
┌─────────────────────────────────────────────────────────┐
│  FRONTEND LAYER                                         │
├─────────────────────────────────────────────────────────┤
│  - HTML5 (Django Templates)                             │
│  - CSS3 (Responsive Design)                             │
│  - JavaScript (Fetch API, Chart.js)                     │
│  - Chart.js (Radar Chart Visualization)                 │
│  - Power BI Client Library (Optional)                   │
└─────────────────────────────────────────────────────────┘
                        │
                        ▼
┌─────────────────────────────────────────────────────────┐
│  APPLICATION LAYER (Django)                             │
├─────────────────────────────────────────────────────────┤
│  - Django 4.2+ Framework                               │
│  - Django Views (Class & Function-based)                │
│  - Django ORM (ready for DB migration)                  │
│  - Django Admin Panel                                   │
│  - CSRF Protection Middleware                           │
│  - JSON Response API                                    │
└─────────────────────────────────────────────────────────┘
                        │
                        ▼
┌─────────────────────────────────────────────────────────┐
│  BUSINESS LOGIC LAYER                                  │
├─────────────────────────────────────────────────────────┤
│  - Anomaly Detection (scikit-learn)                    │
│  - Model Management (joblib)                            │
│  - Power BI Integration (MSAL, requests)                │
│  - Data Processing (pandas)                             │
└─────────────────────────────────────────────────────────┘
                        │
                        ▼
┌─────────────────────────────────────────────────────────┐
│  DATA LAYER                                            │
├─────────────────────────────────────────────────────────┤
│  - CSV Storage (Current)                                │
│  - SQLite Database (Development)                        │
│  - PostgreSQL (Production-ready)                        │
│  - Trained ML Model (anomaly_model.pkl)                 │
└─────────────────────────────────────────────────────────┘
                        │
                        ▼
┌─────────────────────────────────────────────────────────┐
│  EXTERNAL SERVICES (Optional)                          │
├─────────────────────────────────────────────────────────┤
│  - Microsoft Azure AD (Authentication)                  │
│  - Power BI Service (Dashboards)                        │
│  - Power BI Embedded (Report Hosting)                   │
└─────────────────────────────────────────────────────────┘
```

---

## Request/Response Flow

### 1. Prediction Request Flow
```
User Form Submit
     │
     ▼
JavaScript (CSRF Token + JSON)
     │
     ▼
POST /api/predict/
     │
     ▼
Django View: predict()
     │
     ├─► Load anomaly_model.pkl
     │
     ├─► Call detect_anomaly()
     │    │
     │    ├─► Load model
     │    ├─► Normalize input
     │    ├─► Run inference
     │    └─► Compare with averages
     │
     └─► Return JSON Response
          │
          ├─ status: "Normal" or "Anomaly detected"
          ├─ reasons: [list of anomalies]
          ├─ averages: {baseline values}
          └─ inputs: {user submitted values}
     │
     ▼
JavaScript Update (Display Results + Chart)
```

### 2. Power BI Token Request Flow
```
Page Load
     │
     ▼
JavaScript: initializePowerBIEmbed()
     │
     ▼
GET /api/powerbi-token/
     │
     ▼
Django View: get_powerbi_token()
     │
     ├─► Call powerbi_utils.py
     │
     ├─► powerbi_utils.get_access_token()
     │    │
     │    └─► POST to Azure AD OAuth endpoint
     │        │
     │        └─► Return access_token
     │
     └─► powerbi_utils.get_powerbi_embed_token()
          │
          └─► POST to Power BI API (GenerateToken)
              │
              └─► Return embed_token
     │
     ▼
JSON Response with Access Token
     │
     ▼
JavaScript: embedPowerBIReport()
     │
     ▼
Power BI Client Library Load (powerbi.js)
     │
     ▼
Power BI Report Rendered in Browser
```

---

## File Dependency Graph

```
manage.py
├─ routine_anomaly/settings.py (★ CENTRAL CONFIG)
│  └─ POWER_BI_CONFIG (← Update with credentials)
│
├─ routine_anomaly/urls.py
│  └─ predictions.urls
│      ├─ predictions/views.py
│      │  ├─ anomaly_detection.py
│      │  │  └─ anomaly_model.pkl (← Must exist)
│      │  │
│      │  └─ predictions/powerbi_utils.py
│      │      └─ routine_anomaly/settings.py (POWER_BI_CONFIG)
│      │
│      └─ templates/index.html
│          ├─ static/script.js
│          │  └─ /api/predict/ (← Calls views.py)
│          │  └─ /api/powerbi-token/ (← Calls views.py)
│          │
│          └─ static/style.css
│
└─ predictions/models.py (for future database)
```

---

## Deployment Options

### Development
```
python manage.py runserver
├─ SQLite database
├─ Django development server
└─ Static files served by Django
```

### Production with Gunicorn
```
gunicorn routine_anomaly.wsgi
├─ Multiple worker processes
├─ PostgreSQL database
├─ Nginx reverse proxy
└─ Static files via CDN or Nginx
```

### Docker Deployment
```
docker-compose up
├─ PostgreSQL container
├─ Django container (Gunicorn)
├─ Volume mounts for persistence
└─ Network configuration
```

---

## Configuration Management

### settings.py Structure
```
routine_anomaly/settings.py
├─ INSTALLED_APPS
│  ├─ Django built-ins
│  └─ predictions (your app)
│
├─ MIDDLEWARE
│  ├─ SecurityMiddleware
│  ├─ CsrfViewMiddleware (← Protects your API)
│  └─ ... others
│
├─ DATABASES
│  └─ SQLite (development) / PostgreSQL (production)
│
├─ TEMPLATES
│  └─ templates/ directory
│
├─ STATIC_FILES
│  └─ static/ directory
│
└─ POWER_BI_CONFIG (★ Custom)
   ├─ enabled: True/False
   ├─ credentials: client_id, secret, tenant_id
   └─ resources: workspace_id, report_id, dataset_id
```

---

## Data Flow in Anomaly Detection

```
Input Data
├─ wakeup: 7.5 hours
├─ steps: 1200
├─ meals: 3
└─ sleep: 8.0 hours
     │
     ▼
Isolation Forest Model (anomaly_model.pkl)
     │
     ├─► Feature Scaling/Normalization
     │
     ├─► Tree Ensemble Evaluation
     │    └─ Calculates anomaly score
     │
     └─► Threshold Comparison
          └─ contamination = 0.1 (10% expected anomalies)
     │
     ▼
Detection Result: Normal or Anomaly
     │
     ├─ If Anomaly:
     │  └─ Identify which metrics deviate
     │
     └─ If Normal:
        └─ All metrics within range
     │
     ▼
Comparison with Baseline Averages
     │
     ├─ Wake-up: 7.5 vs Avg 7.2 (↑ 0.3 hours)
     ├─ Steps: 1200 vs Avg 1100 (↑ 100 steps)
     ├─ Meals: 3 vs Avg 3.1 (↓ 0.1 meals)
     └─ Sleep: 8.0 vs Avg 7.8 (↑ 0.2 hours)
     │
     ▼
JSON Response to Frontend
     └─ Status: Normal/Anomaly
        Reasons: [specific anomalies found]
        Averages: {baseline comparisons}
        Inputs: {user data}
```

---

## Integration Checklist

- [x] Django project structure created
- [x] Flask routes migrated to Django views
- [x] Templates updated for Django
- [x] JavaScript updated for Django API
- [x] CSRF protection implemented
- [x] Power BI utilities added
- [x] Configuration management setup
- [x] Documentation completed
- [x] Docker files created
- [x] Setup scripts provided
- [x] Validation script included
- [x] Git ignore configured
- [x] Environment variable support added

---

## What's New vs Original

| Feature | Original | New |
|---------|----------|-----|
| Framework | Flask | Django |
| Admin Panel | No | Yes |
| CSRF Protection | No | Yes |
| ORM-ready | No | Yes |
| Power BI Support | No | Yes |
| Docker | No | Yes |
| Environment Vars | No | Yes |
| Structure | Simple | Scalable |
| Documentation | Basic | Comprehensive |

---

**Architecture Status**: ✅ COMPLETE & PRODUCTION-READY

For more details, see the documentation files in the project root.
