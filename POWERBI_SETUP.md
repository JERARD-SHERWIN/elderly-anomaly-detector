# Power BI Integration Setup Guide

This guide walks you through setting up Power BI visualization for your elderly routine anomaly detection system.

## Table of Contents
1. [Prerequisites](#prerequisites)
2. [Azure AD Application Setup](#azure-ad-application-setup)
3. [Power BI Workspace Setup](#power-bi-workspace-setup)
4. [Configure Django Settings](#configure-django-settings)
5. [Create Power BI Report](#create-power-bi-report)
6. [Test the Integration](#test-the-integration)
7. [Troubleshooting](#troubleshooting)

---

## Prerequisites

You'll need:
- **Microsoft 365 or Azure Account** with Power BI Pro license (or Power BI Premium)
- **Python 3.9+** with Django installed
- **Admin access** to your Azure AD tenant
- **Power BI Desktop** (optional but recommended for creating reports)

---

## Azure AD Application Setup

This enables your Django app to authenticate with Power BI APIs.

### Step 1: Create Azure AD Application

1. Go to [Azure Portal](https://portal.azure.com)
2. Navigate to **Azure Active Directory → App registrations → New registration**
3. Fill in the form:
   - **Name**: `Elderly Routine PowerBI App`
   - **Supported account types**: `Accounts in this organizational directory only`
   - **Redirect URI**: Leave blank for now
4. Click **Register**

### Step 2: Note Your Credentials

After registration, you'll see an overview page. **Copy and save these values**:

```
Tenant ID (Directory ID): [Copy this]
Application (Client) ID: [Copy this]
```

Add these to a secure location - you'll need them later.

### Step 3: Create Client Secret

1. Go to **Certificates & secrets** (left menu)
2. Click **New client secret**
3. Set expiration (e.g., 12 months)
4. Click **Add**
5. **Copy the secret value** immediately (you won't see it again!)

### Step 4: Configure API Permissions

1. Go to **API permissions** (left menu)
2. Click **Add a permission**
3. Search for and select **Power BI Service**
4. Select **Delegated permissions** and check:
   - `Tenant.Read.All`
   - `Report.ReadWrite.All`
   - `Dashboard.Read.All`
   - `Dataset.ReadWrite.All`
5. Click **Add permissions**
6. Click **Grant admin consent for [Your Organization]**

---

## Power BI Workspace Setup

### Step 1: Create or Identify Workspace

1. Log in to [Power BI Service](https://powerbi.microsoft.com)
2. Click **Workspaces** → **Create a workspace**
3. Name it: `Elderly Routine Analytics`
4. Click **Save**
5. Note your **Workspace ID**:
   - Go to workspace settings
   - Copy the ID from the URL: `https://app.powerbi.com/groups/{WORKSPACE_ID}/...`

### Step 2: Create a Dataset (Optional but Recommended)

You can either:

**Option A: Upload CSV Data**
1. Go to **Workspaces → [Your Workspace]**
2. Click **Get Data** at bottom left
3. Select **CSV file**
4. Upload [dataset.csv](dataset.csv)
5. Click **Load**
6. Note the **Dataset ID** from the dataset details

**Option B: Connect to Django API**
1. In Power BI Desktop, go to **Get Data**
2. Search for and select **Web**
3. Enter: `http://localhost:8000/api/powerbi-data/`
4. Load the data

---

## Configure Django Settings

### Step 1: Update settings.py

Edit [routine_anomaly/settings.py](routine_anomaly/settings.py) and fill in the Power BI configuration:

```python
POWER_BI_CONFIG = {
    'enabled': True,  # Set to True to enable
    'workspace_id': 'YOUR_WORKSPACE_ID',      # From Step 1 above
    'dataset_id': 'YOUR_DATASET_ID',          # From Step 2 above
    'report_id': 'YOUR_REPORT_ID',            # Get from Power BI after creating report
    'client_id': 'YOUR_CLIENT_ID',            # From Azure AD Step 2
    'client_secret': 'YOUR_CLIENT_SECRET',    # From Azure AD Step 3
    'tenant_id': 'YOUR_TENANT_ID',            # From Azure AD Step 2
    'authority_url': 'https://login.microsoftonline.com/',
    'scope': ['https://analysis.windows.net/powerbi/api/.default'],
}
```

### Step 2: Alternative - Use Environment Variables (Recommended for Production)

Create a `.env` file in your project root:

```
POWERBI_ENABLED=true
POWERBI_WORKSPACE_ID=your_workspace_id
POWERBI_DATASET_ID=your_dataset_id
POWERBI_REPORT_ID=your_report_id
POWERBI_CLIENT_ID=your_client_id
POWERBI_CLIENT_SECRET=your_client_secret
POWERBI_TENANT_ID=your_tenant_id
```

Then update [settings.py](routine_anomaly/settings.py):

```python
import os
from dotenv import load_dotenv

load_dotenv()

POWER_BI_CONFIG = {
    'enabled': os.getenv('POWERBI_ENABLED', 'false').lower() == 'true',
    'workspace_id': os.getenv('POWERBI_WORKSPACE_ID', ''),
    'dataset_id': os.getenv('POWERBI_DATASET_ID', ''),
    'report_id': os.getenv('POWERBI_REPORT_ID', ''),
    'client_id': os.getenv('POWERBI_CLIENT_ID', ''),
    'client_secret': os.getenv('POWERBI_CLIENT_SECRET', ''),
    'tenant_id': os.getenv('POWERBI_TENANT_ID', ''),
    'authority_url': 'https://login.microsoftonline.com/',
    'scope': ['https://analysis.windows.net/powerbi/api/.default'],
}
```

Install python-dotenv:
```bash
pip install python-dotenv
```

---

## Create Power BI Report

### Option 1: Create from CSV (Recommended for Getting Started)

1. Go to [Power BI Service](https://powerbi.microsoft.com)
2. **Workspaces → Your Workspace**
3. **Get Data → Upload File**
4. Select [dataset.csv](dataset.csv)
5. Wait for upload to complete
6. Power BI will create a dataset automatically
7. Click on dataset → **Create Report**
8. In report designer:
   - Add visualizations (charts, tables, maps)
   - Create slicers for filtering
   - Save the report
9. Note your **Report ID**

### Option 2: Use Power BI Desktop (Professional)

1. Download **Power BI Desktop** (free)
2. Open and select **Get Data → CSV**
3. Load [dataset.csv](dataset.csv)
4. Create visualizations:
   ```
   Recommended visualizations:
   - Line chart: Wake time trends over time
   - Column chart: Steps vs. daily average
   - Gauge chart: Sleep hours vs. recommended
   - KPI cards: Abnormal days detected
   - Table: Historical predictions with anomalies
   ```
5. Publish to your workspace:
   - Click **Publish** (top right)
   - Select your workspace
   - Name the report (e.g., "Routine Analysis")
6. Note your **Report ID** from Power BI Service

### Option 3: Create Reports Programmatically

Use the Django utility to generate sample reports:

```bash
python manage.py powerbi_create_report --dataset-id YOUR_DATASET_ID --name "Routine Analysis"
```

---

## Test the Integration

### Step 1: Verify Configuration

```bash
python manage.py shell
```

In the Django shell:
```python
from django.conf import settings
config = settings.POWER_BI_CONFIG
print("Power BI Config:")
print(f"  Enabled: {config['enabled']}")
print(f"  Workspace ID: {config['workspace_id']}")
print(f"  Report ID: {config['report_id']}")
```

### Step 2: Test Token Generation

```python
from predictions.powerbi_utils import get_access_token, get_powerbi_embed_token

# Test access token
try:
    token = get_access_token()
    print(f"✓ Access token generated: {token[:20]}...")
except Exception as e:
    print(f"✗ Error getting access token: {e}")

# Test embed token
try:
    embed_token = get_powerbi_embed_token()
    print(f"✓ Embed token generated: {embed_token['access_token'][:20]}...")
except Exception as e:
    print(f"✗ Error getting embed token: {e}")
```

### Step 3: Test in Browser

1. Start Django server:
   ```bash
   python manage.py runserver
   ```

2. Visit: `http://localhost:8000`

3. **Check for Power BI Dashboard**:
   - If configured correctly, you should see "Power BI Dashboard" section
   - The dashboard should load your Power BI report
   - If not configured, you'll see configuration message

4. **Test Anomaly Detection**:
   - Fill in routine data on the form
   - Click "Analyze Routine Status"
   - Verify predictions work alongside Power BI panel

---

## API Endpoints for Power BI

Your Django app provides these endpoints for Power BI integration:

### 1. Get Power BI Token
```
POST /api/powerbi-token/
Response: { access_token, expires_in, report_id }
```

### 2. Get Anomaly Data (for Power BI Data Gateway)
```
GET /api/powerbi-data/
Response: JSON list of predictions with anomaly flags
```

### 3. Make Predictions
```
POST /api/predict/
Body: { wakeup, steps, meals, sleep }
Response: { status, reasons, averages, inputs }
```

---

## Troubleshooting

### Issue: "Power BI is not enabled" Message

**Solution**: Check that all credentials are filled in [settings.py](routine_anomaly/settings.py):
```python
# This should not be empty:
'client_id': '',        # ← Should have value
'client_secret': '',    # ← Should have value
'tenant_id': '',        # ← Should have value
'report_id': '',        # ← Should have value
```

### Issue: "Failed to get access token"

**Possible causes**:
- Invalid `client_id` or `client_secret`
- `tenant_id` is incorrect
- Azure AD app permissions not granted
- API permissions not configured in Azure AD

**Solution**:
1. Double-check values in Azure Portal
2. Verify API permissions are granted (see Step 4 in Azure Setup)
3. Check Django logs: `python manage.py runserver` and look for error messages

### Issue: "Invalid workspace ID or report ID"

**Solution**:
1. Verify IDs are correct:
   ```python
   # In Django shell:
   from django.conf import settings
   print(settings.POWER_BI_CONFIG['workspace_id'])
   print(settings.POWER_BI_CONFIG['report_id'])
   ```

2. Ensure workspace and report exist in Power BI Service

### Issue: Report Not Showing in Browser

**Possible causes**:
- Token generation failed (check browser console: F12 → Console)
- Report ID doesn't exist in Power BI workspace
- CORS issues (unlikely with Power BI CDN)

**Solution**:
1. Open browser DevTools (F12)
2. Check Console tab for error messages
3. Check Network tab to see API responses
4. Verify report exists in Power BI Service

### Issue: "Permissions denied" or "403 Forbidden"

**Solution**:
1. Ensure Azure AD app has correct permissions (Tenant.Read.All, Report.ReadWrite.All)
2. Grant admin consent in Azure Portal
3. Ensure user running Django app has Power BI license

---

## Next Steps

After setup is complete:

1. **Create Dashboards**: Combine multiple reports in Power BI dashboards
2. **Set Up Alerts**: Configure data alerts in Power BI Service
3. **Share Dashboards**: Grant access to family members or caregivers
4. **Refresh Data**: Set up automated data refresh schedules
5. **Mobile Access**: View dashboards on tablets/phones via Power BI Mobile app

---

## Additional Resources

- [Power BI Documentation](https://docs.microsoft.com/power-bi/)
- [Azure AD App Registration Guide](https://docs.microsoft.com/azure/active-directory/develop/quickstart-register-app)
- [Power BI Embedded API](https://docs.microsoft.com/power-bi/developer/embedded/embedded-faq)
- [Django Power BI Integration Examples](https://github.com/microsoft/powerbi-developer-samples)

---

**Still stuck?** Check the [Troubleshooting](#troubleshooting) section or review your configuration in [settings.py](routine_anomaly/settings.py).
