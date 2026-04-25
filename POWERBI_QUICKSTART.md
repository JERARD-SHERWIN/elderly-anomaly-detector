# Power BI Visualization - Quick Start

Get your elderly routine anomaly detection data visualized in Power BI in 10 minutes.

## Prerequisites

- Microsoft Account (Outlook, Teams, etc.)
- Power BI access (free Power BI Desktop or Pro license)
- Django app running (`python manage.py runserver`)

---

## 5-Minute Setup (No Code Required)

### Step 1: Get Your Data Ready
```bash
# In your project folder, open terminal and run:
python powerbi_manage.py export-csv
```
This exports sample data to `powerbi_export.csv`

### Step 2: Create Power BI Report
1. Go to [PowerBI.com](https://powerbi.com)
2. Click **Workspaces** → **Create a workspace** → Name it "Elderly Routine"
3. Click **Get Data** → **Upload File** → Select `powerbi_export.csv`
4. Power BI will auto-create a report
5. Add visualizations:
   - Line chart for "WakeupTime" over "Date"
   - Column chart for "Steps" over "Date"
   - Card showing "Anomalies Detected" count
   - Table with all details

### Step 3: Copy Your Report ID
1. Click on your report in Power BI
2. Copy the ID from the URL: `https://app.powerbi.com/reports/{REPORT_ID}`

### Step 4: Activate in Django
Edit `routine_anomaly/settings.py`:
```python
POWER_BI_CONFIG = {
    'enabled': True,
    'report_id': 'YOUR_REPORT_ID_HERE',  # ← Paste here
    # ... other fields can stay empty for basic setup
}
```

### Step 5: Test
1. Restart Django: `python manage.py runserver`
2. Visit `http://localhost:8000`
3. You should see Power BI report embedded below the form!

---

## Full Setup (15 Minutes, Recommended for Production)

### Step 1: Create Azure AD App (5 min)

1. Go to [Azure Portal](https://portal.azure.com)
2. **Azure Active Directory** → **App registrations** → **New registration**
3. Name: `Elderly Routine PowerBI`
4. Click **Register**
5. Copy these to a text file:
   - **Tenant ID** (from Directory ID)
   - **Application (Client) ID**

Next:
6. Go to **Certificates & secrets**
7. **New client secret** → Copy the value

Finally:
8. Go to **API permissions**
9. **Add a permission** → **Power BI Service**
10. Check these permissions:
    - Tenant.Read.All
    - Report.ReadWrite.All
    - Dashboard.Read.All
    - Dataset.ReadWrite.All
11. **Grant admin consent**

### Step 2: Create Power BI Workspace (5 min)

1. Go to [PowerBI.com](https://powerbi.com)
2. **Workspaces** → **Create a workspace**
3. Name: `Elderly Routine Analytics`
4. Copy the **Workspace ID** from workspace settings

### Step 3: Upload Data & Create Report (5 min)

```bash
python powerbi_manage.py export-csv
```

1. In Power BI: **Get Data** → **Upload CSV** → Select `powerbi_export.csv`
2. Create report with visualizations
3. Copy **Report ID** from URL

### Step 4: Configure Django (5 min)

Edit `routine_anomaly/settings.py`:
```python
POWER_BI_CONFIG = {
    'enabled': True,
    'client_id': 'YOUR_CLIENT_ID',           # From Azure AD
    'client_secret': 'YOUR_CLIENT_SECRET',   # From Azure AD
    'tenant_id': 'YOUR_TENANT_ID',           # From Azure AD
    'workspace_id': 'YOUR_WORKSPACE_ID',     # From Power BI
    'report_id': 'YOUR_REPORT_ID',           # From Power BI
    'dataset_id': '',                        # Optional
    'authority_url': 'https://login.microsoftonline.com/',
    'scope': ['https://analysis.windows.net/powerbi/api/.default'],
}
```

### Step 5: Test & Deploy

```bash
# Test configuration
python powerbi_manage.py check

# Test connection
python powerbi_manage.py test-connection

# Run app
python manage.py runserver
```

Visit: `http://localhost:8000` → Should show embedded Power BI report!

---

## Usage

### View Your Dashboard
- Visit `http://localhost:8000`
- Anomaly form on left
- Live Power BI dashboard on right
- Fill form → Click "Analyze" → See predictions

### Export Data
```bash
# Export to CSV
python powerbi_manage.py export-csv

# Export to JSON
python powerbi_manage.py export-json

# Check configuration
python powerbi_manage.py check

# Test Power BI connection
python powerbi_manage.py test-connection
```

### Update Dashboard
1. Analyze more routines in the web form
2. Go to Power BI and refresh the data
3. Dashboard updates automatically

---

## API Endpoints

### Get Power BI Token
```
POST http://localhost:8000/api/powerbi-token/
Returns: { access_token, expires_in, report_id }
```

### Get Data for Power BI
```
GET http://localhost:8000/api/powerbi-data/?format=json
GET http://localhost:8000/api/powerbi-data/?format=csv
Returns: JSON or CSV of predictions with anomalies
```

### Make Prediction
```
POST http://localhost:8000/api/predict/
Body: { wakeup: 7.0, steps: 1200, meals: 3, sleep: 21.5 }
Returns: { status, reasons, averages, inputs }
```

---

## Visualization Ideas

### What to Display in Power BI

#### Recommended Charts:
1. **Line Chart**: Wake-up time trends
   - X-axis: Date
   - Y-axis: Wake-up time
   - Title: "Morning Routine Consistency"

2. **Column Chart**: Daily steps
   - X-axis: Date
   - Y-axis: Steps
   - Color by Anomaly Status
   - Title: "Activity Levels"

3. **Gauge Chart**: Sleep hours vs. target
   - Value: Sleep hours
   - Target: 8 hours
   - Title: "Sleep Quality"

4. **KPI Card**: Anomalies this month
   - Value: Count of anomalies
   - Trend: % change from last month
   - Title: "Unusual Activity Days"

5. **Table**: Full data view
   - Columns: Date, Wake-up, Steps, Meals, Sleep, Status
   - Filters: Date range, Anomaly status
   - Title: "Detailed History"

6. **Pie Chart**: Anomaly breakdown
   - Values: Normal vs. Anomaly
   - Title: "Routine Consistency"

---

## Troubleshooting

### Issue: Power BI section not showing
**Solution**:
```bash
python powerbi_manage.py check
# Should show all credentials marked as "✓ Set"
```

### Issue: "Failed to get embed token"
**Solution**:
1. Double-check credentials in `settings.py`
2. Verify Azure AD permissions are granted
3. Check browser console (F12) for detailed error

### Issue: Report not loading
**Solution**:
1. Verify Report ID is correct in `settings.py`
2. Check report exists in Power BI workspace
3. Ensure you have Power BI Pro or Premium license

### Issue: Certificate/Secret expired
**Solution**:
1. Go back to Azure Portal
2. **App registrations** → Your app → **Certificates & secrets**
3. Create new secret
4. Update `settings.py` with new secret

---

## Next Steps

After setup:

1. **Monitor Real Data**:
   - Use the web form to log real routine data
   - Power BI refreshes with new predictions

2. **Share with Caregivers**:
   - In Power BI, share your dashboard
   - Family can view from any device

3. **Set Up Alerts**:
   - In Power BI: Click report → **More options** → **Subscribe**
   - Get email alerts for anomalies

4. **Mobile Access**:
   - Download Power BI app
   - View dashboard on tablets/phones

5. **Advanced Dashboards**:
   - Combine multiple reports
   - Add KPI cards for trends
   - Connect historical data

---

## File Reference

- **Setup**: `routine_anomaly/settings.py` (POWER_BI_CONFIG section)
- **Utilities**: `powerbi_manage.py` (export, test, configure)
- **API**: `predictions/urls.py` and `predictions/views.py`
- **Frontend**: `templates/index.html` (Power BI embed section)
- **Details**: [POWERBI_SETUP.md](POWERBI_SETUP.md) (comprehensive guide)

---

## Support

- **Configuration Help**: Run `python powerbi_manage.py configure`
- **Connection Test**: Run `python powerbi_manage.py test-connection`
- **Data Export**: Run `python powerbi_manage.py export-csv`
- **Full Guide**: See [POWERBI_SETUP.md](POWERBI_SETUP.md)

---

**Ready?** Start with Step 1 above and you'll have Power BI visualization in minutes! 🎉
