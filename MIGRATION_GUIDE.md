# Django to Flask Migration Guide

## Summary of Changes

This guide documents all the changes made to migrate the project from Flask to Django.

### 1. File Structure Changes

**Before (Flask)**:
```
project/
├── app.py (main Flask app)
├── anomaly_detection.py
├── train_model.py
├── requirements.txt
├── static/
│   ├── style.css
│   └── script.js
└── templates/
    └── index.html
```

**After (Django)**:
```
project/
├── manage.py (Django management)
├── routine_anomaly/ (Django project package)
│   ├── __init__.py
│   ├── settings.py (configuration)
│   ├── urls.py (routing)
│   ├── wsgi.py (WSGI app)
│   └── asgi.py (ASGI app)
├── predictions/ (Django app)
│   ├── __init__.py
│   ├── apps.py
│   ├── admin.py
│   ├── models.py
│   ├── views.py (request handlers)
│   ├── urls.py (app routing)
│   └── powerbi_utils.py (NEW - Power BI integration)
├── anomaly_detection.py (unchanged)
├── train_model.py (unchanged)
├── requirements.txt (updated)
├── static/ (same structure)
│   ├── style.css (updated for Django)
│   └── script.js (updated for Django)
├── templates/ (same structure)
│   └── index.html (updated for Django templates)
├── .env.example (NEW - configuration template)
└── README_DJANGO_POWERBI.md (NEW - documentation)
```

### 2. Code Changes

#### Flask → Django Views

**Flask** (`app.py`):
```python
@app.route('/api/predict', methods=['POST'])
def predict():
    data = request.json
    # ... process data
    return jsonify({...})
```

**Django** (`predictions/views.py`):
```python
@csrf_exempt
@require_http_methods(["POST"])
def predict(request):
    data = json.loads(request.body)
    # ... process data
    return JsonResponse({...})
```

#### URL Routing

**Flask**:
- Routes defined in `app.py` with `@app.route()`
- Single entry point

**Django**:
- Project-level URLs in `routine_anomaly/urls.py`
- App-level URLs in `predictions/urls.py`
- More modular and scalable

#### Templates

**Flask** (plain HTML):
```html
<link rel="stylesheet" href="/static/style.css">
<script src="/static/script.js"></script>
```

**Django** (Django template tags):
```html
{% load static %}
<link rel="stylesheet" href="{% static 'style.css' %}">
<script src="{% static 'script.js' %}"></script>
```

### 3. Frontend Changes

#### JavaScript API Calls

**Flask**:
```javascript
fetch('/api/predict', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' }
})
```

**Django**:
```javascript
fetch('/api/predict/', {  // Note: trailing slash
    method: 'POST',
    headers: {
        'Content-Type': 'application/json',
        'X-CSRFToken': getCookie('csrftoken')  // CSRF protection
    }
})
```

### 4. Dependencies

**Flask**:
```
pandas
scikit-learn
joblib
flask
```

**Django**:
```
pandas
scikit-learn
joblib
Django>=4.2
python-decouple
requests
msal
```

New packages:
- `Django`: Web framework
- `python-decouple`: Environment variable management
- `requests`: HTTP library for Power BI API
- `msal`: Microsoft Authentication Library for Azure

### 5. Configuration Management

**Flask**: Simple configuration in code
**Django**: Settings in `settings.py` with environment variable support

Power BI configuration in `settings.py`:
```python
POWER_BI_CONFIG = {
    'enabled': True,
    'client_id': os.getenv('POWER_BI_CLIENT_ID'),
    # ... other settings
}
```

### 6. New Features Added

1. **Power BI Integration**
   - `predictions/powerbi_utils.py`: Token generation and configuration
   - `get_powerbi_token()`: Generate embed tokens
   - `get_access_token()`: Azure AD authentication

2. **CSRF Protection**
   - Django's built-in CSRF middleware
   - Tokens required for POST requests

3. **Better Project Structure**
   - Separation of concerns
   - Scalable app architecture
   - Admin interface at `/admin/`

4. **Environment Variable Support**
   - `.env.example` template
   - `python-decouple` for easy configuration
   - Production-ready setup

### 7. Running the Application

**Flask**:
```bash
python app.py
```

**Django**:
```bash
python manage.py runserver
```

Or with custom host/port:
```bash
python manage.py runserver 0.0.0.0:5000
```

### 8. API Changes

**Endpoint URL changes**:
- `/api/predict` → `/api/predict/` (trailing slash required)
- New endpoint: `/api/powerbi-token/` for Power BI integration

**Request format**:
- CSRF token required in Django (added automatically with `getCookie()`)

### 9. Advantages of Django Over Flask

1. **Batteries-included framework**
   - Admin interface
   - ORM (Django ORM)
   - Authentication system
   - Middleware system

2. **Security**
   - Built-in CSRF protection
   - SQL injection prevention
   - XSS protection
   - Secure password hashing

3. **Scalability**
   - Better for large projects
   - Modular app structure
   - Easy to add features

4. **Community & Documentation**
   - Large, active community
   - Comprehensive documentation
   - Many third-party packages

### 10. Migration Checklist

- [x] Create Django project structure
- [x] Create predictions app
- [x] Migrate views to Django
- [x] Update URL routing
- [x] Update templates for Django
- [x] Update JavaScript for Django API
- [x] Add Power BI integration
- [x] Update requirements.txt
- [x] Create configuration management
- [x] Add documentation
- [ ] Write unit tests
- [ ] Set up CI/CD
- [ ] Deploy to production

### 11. Next Steps

1. **Install dependencies**: `pip install -r requirements.txt`
2. **Train model**: `python train_model.py`
3. **Run development server**: `python manage.py runserver`
4. **Configure Power BI** (optional, see README)
5. **Deploy to production** (Gunicorn, Docker, etc.)

### 12. Troubleshooting

If you encounter issues:

1. Check that all dependencies are installed
2. Ensure model file exists (`anomaly_model.pkl`)
3. Verify Django settings are correct
4. Check browser console for JavaScript errors
5. Review Django logs for backend errors

---

For more information, see `README_DJANGO_POWERBI.md`
