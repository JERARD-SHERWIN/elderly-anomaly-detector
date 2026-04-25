# Elderly Routine Anomaly Detection - Django + Power BI Integration

This project has been migrated from Flask to Django and now includes Power BI integration for advanced data visualization and analytics.

## Features

- **Flask to Django Migration**: Full conversion to Django framework with proper project structure
- **Anomaly Detection**: AI-powered detection of anomalies in elderly daily routines
- **Power BI Integration**: Embed Power BI dashboards for advanced analytics and visualization
- **RESTful API**: Clean API endpoints for anomaly prediction
- **Responsive Design**: Modern UI that works on desktop and mobile devices

## Project Structure

```
elderly_routine_project/
├── manage.py                      # Django management script
├── routine_anomaly/               # Main Django project
│   ├── settings.py               # Django settings (includes Power BI config)
│   ├── urls.py                   # Main URL routing
│   ├── wsgi.py                   # WSGI application
│   └── asgi.py                   # ASGI application
├── predictions/                   # Django app for predictions
│   ├── views.py                  # View handlers
│   ├── urls.py                   # App-level URL routing
│   ├── models.py                 # Database models (for future use)
│   └── powerbi_utils.py          # Power BI integration utilities
├── templates/
│   └── index.html                # Main HTML template (Django template format)
├── static/
│   ├── style.css                 # Stylesheet
│   └── script.js                 # Frontend JavaScript
├── dataset.csv                   # Training dataset
├── train_model.py                # ML model training script
├── anomaly_detection.py          # Core anomaly detection logic
├── requirements.txt              # Python dependencies
└── README_DJANGO_POWERBI.md      # This file
```

## Installation & Setup

### 1. Prerequisites

- Python 3.9+
- pip (Python package manager)
- Power BI workspace (if you want to use Power BI integration)
- Azure AD application (if you want to use Power BI embedding)

### 2. Create Virtual Environment

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Train the ML Model

Before running the application, you need to train the anomaly detection model:

```bash
python train_model.py
```

This creates `anomaly_model.pkl` which is required for predictions.

### 5. Run Django Application

```bash
# Apply migrations (if any)
python manage.py migrate

# Create superuser (optional, for admin panel)
python manage.py createsuperuser

# Start development server
python manage.py runserver
```

The application will be available at: `http://localhost:8000`

## API Endpoints

### 1. Home Page
- **URL**: `/`
- **Method**: GET
- **Description**: Displays the main interface with prediction form and Power BI dashboard

### 2. Anomaly Prediction API
- **URL**: `/api/predict/`
- **Method**: POST
- **Headers**: `Content-Type: application/json`, `X-CSRFToken: <csrf-token>`
- **Request Body**:
```json
{
    "wakeup": 7.5,
    "steps": 1200,
    "meals": 3,
    "sleep": 8.0
}
```
- **Response**:
```json
{
    "status": "Normal",
    "reasons": [],
    "averages": {
        "wakeup": 7.2,
        "steps": 1100,
        "meals": 3.1,
        "sleep": 7.8
    },
    "inputs": {
        "wakeup": 7.5,
        "steps": 1200,
        "meals": 3,
        "sleep": 8.0
    }
}
```

### 3. Power BI Embed Token API
- **URL**: `/api/powerbi-token/`
- **Method**: GET
- **Description**: Generates embed token for Power BI report
- **Response**:
```json
{
    "access_token": "<embed-token>",
    "expires_in": "2024-04-12T15:30:00",
    "report_id": "<your-report-id>"
}
```

## Power BI Integration Setup

### Prerequisites for Power BI Integration

1. **Power BI Premium or Embedded Capacity**: Required for embed tokens
2. **Azure AD Application**: For authentication
3. **Service Principal or User Account**: For generating embed tokens

### Step 1: Create Azure AD Application

1. Go to [Azure Portal](https://portal.azure.com)
2. Navigate to **Azure Active Directory** → **App registrations** → **New registration**
3. Enter application name: "Elderly Routine Monitor"
4. Select supported account types and register
5. Note the **Application (client) ID** and **Directory (tenant) ID**

### Step 2: Create Client Secret

1. In your app registration, go to **Certificates & secrets**
2. Click **New client secret**
3. Copy the secret value (you'll need this)

### Step 3: Configure Power BI

1. Go to [Power BI Admin Portal](https://app.powerbi.com/admin-portal)
2. **Tenant settings** → Enable appropriate settings for your authentication method
3. Create a Power BI workspace
4. Create/publish a report for elderly routine monitoring
5. Note the following IDs:
   - **Workspace ID**: Found in workspace URL
   - **Report ID**: Found in report URL
   - **Dataset ID**: Found in dataset settings

### Step 4: Update Django Settings

Edit `routine_anomaly/settings.py` and update the `POWER_BI_CONFIG` dictionary:

```python
POWER_BI_CONFIG = {
    'enabled': True,
    'workspace_id': 'your-workspace-id',
    'dataset_id': 'your-dataset-id',
    'report_id': 'your-report-id',
    'client_id': 'your-client-id',
    'client_secret': 'your-client-secret',
    'tenant_id': 'your-tenant-id',
    'authority_url': 'https://login.microsoftonline.com/',
    'scope': ['https://analysis.windows.net/powerbi/api/.default'],
}
```

### Step 5: Test Power BI Integration

1. Start the Django development server
2. Navigate to the home page
3. Power BI dashboard should appear (if credentials are correct)

## Configuration Files

### Django Settings (`routine_anomaly/settings.py`)

Key configurations:
- **DEBUG**: Set to False in production
- **ALLOWED_HOSTS**: Add your domain in production
- **POWER_BI_CONFIG**: Configure Power BI credentials here
- **DATABASES**: Currently using SQLite (change for production)

### Environment Variables (Optional)

Create a `.env` file for sensitive data (recommended for production):

```
DJANGO_SECRET_KEY=your-secret-key
DJANGO_DEBUG=False
ALLOWED_HOSTS=yourdomain.com
POWER_BI_CLIENT_ID=your-client-id
POWER_BI_CLIENT_SECRET=your-client-secret
POWER_BI_TENANT_ID=your-tenant-id
```

Then update settings.py to use these:

```python
from decouple import config

SECRET_KEY = config('DJANGO_SECRET_KEY')
DEBUG = config('DJANGO_DEBUG', default=False, cast=bool)
ALLOWED_HOSTS = config('ALLOWED_HOSTS', default='localhost').split(',')
```

## Usage

### Making Predictions

1. Open the application in browser
2. Enter daily routine data:
   - **Wake-up Time**: Time in 24-hour format (e.g., 7.5 for 7:30 AM)
   - **Steps**: Total daily steps
   - **Meals**: Number of meals eaten
   - **Sleep**: Sleep duration in hours
3. Click "Analyze Routine Status"
4. View results showing:
   - Anomaly status (Normal or Anomaly Detected)
   - Comparison with baseline averages
   - Visual chart representation

### Power BI Dashboard

The embedded Power BI dashboard displays:
- Historical trends
- Statistical analysis
- Interactive visualizations
- Filtering and drill-down capabilities

## Development

### Running Tests

```bash
python manage.py test predictions
```

### Creating New Features

1. Generate new app: `python manage.py startapp <appname>`
2. Add models in `models.py`
3. Create views in `views.py`
4. Add URLs in `urls.py`
5. Run migrations: `python manage.py makemigrations` then `python manage.py migrate`

### Database Models (Future Enhancement)

Currently using CSV storage. To switch to database:

1. Uncomment models in `predictions/models.py`
2. Create migrations: `python manage.py makemigrations`
3. Apply migrations: `python manage.py migrate`
4. Update views to use models instead of CSV

## Troubleshooting

### Power BI Dashboard Not Loading

- Check credentials in `settings.py`
- Verify Azure AD application has correct permissions
- Check browser console for errors
- Ensure Power BI report is published and accessible

### Model Not Found Error

```
Model not found! Please run `python train_model.py` first.
```

Solution: Run the training script to create `anomaly_model.pkl`

### CSRF Token Errors

- Ensure `{% csrf_token %}` is in your form
- Check that CSRF middleware is enabled in `MIDDLEWARE`
- Clear browser cookies and try again

### Connection Refused

- Make sure Django development server is running
- Check that you're using the correct port (default: 8000)
- Verify no other service is using port 8000

## Deployment

### Production Deployment with Gunicorn

```bash
pip install gunicorn

# Run with Gunicorn (4 workers)
gunicorn routine_anomaly.wsgi:application --workers 4 --bind 0.0.0.0:8000
```

### Using Docker

Create a `Dockerfile`:

```dockerfile
FROM python:3.9
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
```

## Security Considerations

1. **Change SECRET_KEY**: Generate a new one in production
2. **Set DEBUG = False**: In production
3. **Use Environment Variables**: For sensitive data
4. **HTTPS Only**: Enable SSL/TLS in production
5. **CORS Configuration**: If frontend is separate
6. **Database Security**: Use strong credentials, encrypted connections

## Performance Optimization

1. **Caching**: Add caching for Power BI tokens
2. **Database Indexing**: Index frequently queried fields
3. **Load Balancing**: Use multiple worker processes
4. **CDN**: Serve static files via CDN

## Additional Resources

- [Django Documentation](https://docs.djangoproject.com/)
- [Power BI Developer Documentation](https://learn.microsoft.com/power-bi/developer/)
- [Azure AD Authentication](https://learn.microsoft.com/azure/active-directory/)
- [scikit-learn Anomaly Detection](https://scikit-learn.org/stable/modules/outlier_detection.html)

## Support & Feedback

For issues, questions, or feature requests, please refer to the project documentation or create an issue in the repository.

## License

This project is provided as-is for healthcare monitoring purposes.

---

**Last Updated**: April 2024  
**Django Version**: 4.2+  
**Python Version**: 3.9+
