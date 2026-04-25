# Django + Power BI Integration - Quick Reference Guide

## Quick Start Commands

### Initial Setup
```bash
# 1. Create and activate virtual environment
python -m venv venv
venv\Scripts\activate          # Windows
source venv/bin/activate       # macOS/Linux

# 2. Install dependencies
pip install -r requirements.txt

# 3. Train the ML model (IMPORTANT - must be done first)
python train_model.py

# 4. Run migrations
python manage.py migrate

# 5. Start development server
python manage.py runserver
```

Visit: `http://localhost:8000`

## Django Commands

### Development
```bash
# Start development server
python manage.py runserver

# Start on specific port
python manage.py runserver 0.0.0.0:8000

# Create new Django app
python manage.py startapp appname

# Create superuser for admin panel
python manage.py createsuperuser

# Access admin panel
# Navigate to: http://localhost:8000/admin
```

### Database
```bash
# Create migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Show migration status
python manage.py showmigrations

# Revert migration
python manage.py migrate appname 0001
```

### Testing
```bash
# Run all tests
python manage.py test

# Run specific app tests
python manage.py test predictions

# Run with verbosity
python manage.py test predictions -v 2
```

### Utilities
```bash
# Django shell (Python REPL with Django context)
python manage.py shell

# Check for issues
python manage.py check

# Collect static files (production)
python manage.py collectstatic

# Clear cache
python manage.py clear_cache
```

## File Structure Reference

```
elderly_routine_project/
│
├── Django Project Config
├── manage.py                    # Django management script
├── routine_anomaly/
│   ├── settings.py             # MAIN CONFIG - POWER BI SETTINGS HERE
│   ├── urls.py                 # Main URL routing
│   ├── wsgi.py                 # Production WSGI
│   └── asgi.py                 # Production ASGI
│
├── Predictions App
├── predictions/
│   ├── views.py                # Views (request handlers)
│   ├── urls.py                 # App URLs
│   ├── models.py               # Database models (future)
│   ├── powerbi_utils.py        # Power BI integration
│   └── admin.py                # Admin configuration
│
├── Frontend
├── templates/
│   └── index.html              # Django template (has {% csrf_token %})
├── static/
│   ├── style.css               # Styling
│   └── script.js               # Frontend JS (updated for Django)
│
├── ML Models
├── anomaly_detection.py        # Core anomaly detection
├── train_model.py              # ML model training
├── anomaly_model.pkl           # Trained model (generated)
├── dataset.csv                 # Training data
│
├── Configuration & Documentation
├── requirements.txt            # Python dependencies
├── .env.example                # Environment variables template
├── .env                        # (Create from .env.example - DON'T COMMIT)
├── README_DJANGO_POWERBI.md    # Full documentation
├── MIGRATION_GUIDE.md          # Flask → Django migration details
├── QUICK_REFERENCE.md          # This file
└── setup.sh / setup.bat        # Automated setup script
```

## API Endpoints

### Home & Web Interface
```
GET  /                          Home page with form and Power BI dashboard
```

### Prediction API
```
POST /api/predict/              Anomaly detection prediction
Headers: Content-Type: application/json
         X-CSRFToken: <csrf-token>

Request:
{
    "wakeup": 7.5,
    "steps": 1200,
    "meals": 3,
    "sleep": 8.0
}

Response:
{
    "status": "Normal",                    # "Normal" or "Anomaly detected"
    "reasons": [],                         # List of anomalies found
    "averages": {...},                     # Baseline averages
    "inputs": {...}                        # Your submitted data
}
```

### Power BI
```
GET  /api/powerbi-token/        Get Power BI embed token
Headers: (none required)

Response:
{
    "access_token": "<embed-token>",
    "expires_in": "2024-04-12T15:30:00",
    "report_id": "<report-id>"
}
```

## Settings Configuration (settings.py)

### Key Settings
```python
# Security
DEBUG = False                               # Set to False in production
SECRET_KEY = 'change-in-production'
ALLOWED_HOSTS = ['yourdomain.com']

# Installed Apps
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'predictions',                          # Your app
]

# Database
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# Static Files
STATIC_URL = '/static/'
STATICFILES_DIRS = [os.path.join(BASE_DIR, 'static')]
STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')

# Power BI Configuration
POWER_BI_CONFIG = {
    'enabled': True/False,
    'workspace_id': '<your-workspace-id>',
    'dataset_id': '<your-dataset-id>',
    'report_id': '<your-report-id>',
    'client_id': '<your-client-id>',
    'client_secret': '<your-client-secret>',
    'tenant_id': '<your-tenant-id>',
}
```

## Power BI Setup Checklist

- [ ] Create Azure AD Application
- [ ] Get Client ID and Secret
- [ ] Get Tenant ID
- [ ] Create Power BI workspace
- [ ] Create/Upload Power BI report
- [ ] Get Workspace ID
- [ ] Get Report ID
- [ ] Get Dataset ID
- [ ] Update settings.py with credentials
- [ ] Test Power BI token generation
- [ ] Verify dashboard displays correctly

## Debugging Tips

### Django Debug
```python
# In views.py
import logging
logger = logging.getLogger(__name__)
logger.info("Your message here")

# In settings.py - enable debug output
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
        },
    },
    'root': {
        'handlers': ['console'],
        'level': 'DEBUG',
    },
}
```

### Check Model Training
```bash
# Verify anomaly_model.pkl exists
ls anomaly_model.pkl              # macOS/Linux
dir anomaly_model.pkl             # Windows

# If missing, train it:
python train_model.py
```

### Test API Endpoints
```bash
# Test prediction endpoint
curl -X POST http://localhost:8000/api/predict/ \
  -H "Content-Type: application/json" \
  -d '{"wakeup": 7.5, "steps": 1200, "meals": 3, "sleep": 8.0}'

# Test Power BI token endpoint
curl http://localhost:8000/api/powerbi-token/
```

### View Logs
```bash
# Django development server shows logs in console
# Check for:
# - 500 errors
# - 404 errors
# - CSRF issues
# - Import errors
```

## Common Issues & Solutions

| Issue | Solution |
|-------|----------|
| "Model not found" error | Run `python train_model.py` first |
| CSRF token errors | Ensure `{% csrf_token %}` in form, check middleware |
| Power BI not loading | Verify credentials in settings.py |
| Port 8000 already in use | `python manage.py runserver 8001` |
| Import errors | Check all files are in right directories |
| Templates not found | Verify TEMPLATES setting in settings.py |
| Static files not loading | Run `python manage.py collectstatic` |
| Database locked | Delete `db.sqlite3` and re-migrate |

## Production Deployment

### With Gunicorn
```bash
pip install gunicorn
gunicorn routine_anomaly.wsgi:application --workers 4 --bind 0.0.0.0:8000
```

### With Docker
```bash
docker build -t elderly-routine .
docker run -p 8000:8000 elderly-routine
```

### Environment Variables (.env)
```bash
DJANGO_SECRET_KEY=your-secret-key
DJANGO_DEBUG=False
ALLOWED_HOSTS=yourdomain.com
POWER_BI_CLIENT_ID=your-client-id
POWER_BI_CLIENT_SECRET=your-client-secret
POWER_BI_TENANT_ID=your-tenant-id
```

## Important Notes

1. **SECURITY**: Never commit `.env` file to version control
2. **MODEL**: Always run `train_model.py` before starting the app
3. **STATIC FILES**: Run `collectstatic` before production deployment
4. **DEBUG**: Set `DEBUG = False` in production
5. **SECRET_KEY**: Change default secret key in production
6. **CSRF**: Always include CSRF token in POST forms
7. **HTTPS**: Use HTTPS in production (set `SECURE_SSL_REDIRECT = True`)

## Useful Links

- [Django Documentation](https://docs.djangoproject.com/)
- [Django REST Framework](https://www.django-rest-framework.org/)
- [Power BI Developer](https://learn.microsoft.com/power-bi/developer/)
- [Azure AD Authentication](https://learn.microsoft.com/azure/active-directory/)

---

For detailed information, see:
- `README_DJANGO_POWERBI.md` - Full documentation
- `MIGRATION_GUIDE.md` - Flask to Django migration details
- `routine_anomaly/settings.py` - Configuration detailed comments
