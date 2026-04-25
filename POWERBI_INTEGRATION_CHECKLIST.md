# Power BI Integration - Complete Checklist

✅ = Completed | ⬜ = To Do

---

## PHASE 1: Setup & Configuration (Start Here)

### Azure AD Application Setup
- [ ] Create Azure AD app registration
- [ ] Copy Tenant ID (Directory ID)
- [ ] Copy Client ID (Application ID)
- [ ] Create Client Secret
- [ ] Configure API permissions (Tenant.Read.All, Report.ReadWrite.All, etc.)
- [ ] Grant admin consent

### Power BI Workspace Setup
- [ ] Create Power BI workspace (or use existing)
- [ ] Note Workspace ID
- [ ] Upload initial dataset (CSV or Web source)
- [ ] Note Dataset ID (if applicable)

### Django Configuration
- [ ] Edit `routine_anomaly/settings.py`
- [ ] Fill in all POWER_BI_CONFIG fields:
  - `enabled: True`
  - `tenant_id`
  - `client_id`
  - `client_secret`
  - `workspace_id`
  - `report_id`
- [ ] Save settings

---

## PHASE 2: Testing & Validation

### Configuration Verification
- [ ] Run: `python powerbi_manage.py check`
  - [ ] All fields marked as "✓ Set"
- [ ] Run: `python powerbi_manage.py test-connection`
  - [ ] Access token generated successfully
  - [ ] Embed token generated successfully
  - [ ] Power BI config generated

### Data Export
- [ ] Run: `python powerbi_manage.py export-csv`
  - [ ] Verify `powerbi_export.csv` created
  - [ ] Contains sample data with anomalies
- [ ] (Optional) Run: `python powerbi_manage.py export-json`
  - [ ] Verify `powerbi_export.json` created

### Django Application Test
- [ ] Start Django: `python manage.py runserver`
- [ ] Visit: http://localhost:8000
- [ ] Verify page loads without errors
- [ ] Check browser console (F12) - should not show errors

---

## PHASE 3: Power BI Report Creation

### Report Creation
- [ ] Create new report in Power BI Service or Desktop
- [ ] Data source: CSV or Web endpoint (`/api/powerbi-data/`)
- [ ] (Optional) Connect to Django database directly

### Visualizations
- [ ] Add KPI Cards:
  - [ ] Days Monitored
  - [ ] Anomalies Detected
  - [ ] Consistency %
  - [ ] Avg Sleep Hours
- [ ] Add Trend Charts:
  - [ ] Wake-up time (Line Chart)
  - [ ] Activity levels (Column Chart)
  - [ ] Sleep patterns (Area Chart)
  - [ ] Meal frequency (Line Chart)
- [ ] Add Summary Charts:
  - [ ] Status breakdown (Pie Chart)
  - [ ] Detailed table (Table visualization)
- [ ] Add Filters/Slicers:
  - [ ] Date range selector
  - [ ] Status filter (Normal/Anomaly)
  - [ ] Anomaly type filter

### Report Publishing
- [ ] Save report with name: "Elderly Routine Analysis"
- [ ] Publish to your Power BI workspace
- [ ] Copy **Report ID** from URL
- [ ] Update `settings.py` with Report ID

---

## PHASE 4: Django Integration

### API Endpoints Verification
- [ ] Test POST `/api/predict/`
  - [ ] Submit routine data
  - [ ] Receive anomaly predictions
- [ ] Test GET `/api/powerbi-data/?format=json`
  - [ ] Receive JSON data export
- [ ] Test GET `/api/powerbi-data/?format=csv`
  - [ ] Receive CSV data export
- [ ] Test POST `/api/powerbi-token/`
  - [ ] Receive embed token (if configured)

### Frontend Integration
- [ ] Power BI section visible on homepage
- [ ] Power BI report embedded below form
- [ ] Report loads without errors
- [ ] Can interact with report (filters, drill-down)

---

## PHASE 5: Production Deployment

### Security
- [ ] Client Secret moved to environment variable (.env)
- [ ] Remove hardcoded credentials from `settings.py`
- [ ] Set `DEBUG = False` in settings
- [ ] Configure ALLOWED_HOSTS correctly
- [ ] Set CSRF_TRUSTED_ORIGINS for Power BI domain

### Performance
- [ ] Test Power BI token caching
- [ ] Verify API response times < 2 seconds
- [ ] Load-test with multiple concurrent users
- [ ] Monitor error logs

### Data Consistency
- [ ] Set up automated data refresh schedule
- [ ] Configure Power BI data gateway (if needed)
- [ ] Test data updates end-to-end

### Monitoring
- [ ] Set up logging for Power BI errors
- [ ] Configure alerts for failed tokens
- [ ] Monitor API usage
- [ ] Check Power BI service status regularly

---

## PHASE 6: User Access & Sharing

### Access Control
- [ ] Assign Power BI license(s) to users
- [ ] Share Power BI app with stakeholders
- [ ] Grant appropriate permissions (View/Edit)
- [ ] Set up role-based access if needed

### Documentation
- [ ] Provide users with dashboard guide
- [ ] Document how to interpret anomalies
- [ ] Create troubleshooting guide for users
- [ ] Set up help documentation

### Training
- [ ] Train primary caregiver on dashboard
- [ ] Explain anomaly indicators
- [ ] Show how to set up alerts
- [ ] Demo mobile access

---

## PHASE 7: Ongoing Maintenance

### Weekly
- [ ] Monitor anomaly detection accuracy
- [ ] Check for data loading issues
- [ ] Review user feedback

### Monthly
- [ ] Analyze dashboard usage metrics
- [ ] Review anomaly patterns
- [ ] Update visualizations if needed
- [ ] Check Power BI service limits

### Quarterly
- [ ] Refresh credentials (rotate secrets)
- [ ] Review and adjust anomaly thresholds
- [ ] Update dashboard design based on feedback
- [ ] Performance optimization review

---

## Quick Reference: Commands

```bash
# Check configuration
python powerbi_manage.py check

# Test connection
python powerbi_manage.py test-connection

# Export data to CSV
python powerbi_manage.py export-csv

# Export data to JSON
python powerbi_manage.py export-json

# Interactive configuration
python powerbi_manage.py configure

# Start Django
python manage.py runserver

# Access application
# http://localhost:8000
```

---

## Files Reference

| File | Purpose |
|------|---------|
| `routine_anomaly/settings.py` | Main Power BI configuration |
| `predictions/powerbi_utils.py` | Power BI API utilities |
| `predictions/views.py` | Django views (predict, token, export) |
| `predictions/urls.py` | URL routing |
| `templates/index.html` | Power BI embedded report |
| `static/script.js` | Frontend JavaScript |
| `powerbi_manage.py` | Management utility script |

---

## Documentation Reference

| Document | Purpose |
|----------|---------|
| `POWERBI_QUICKSTART.md` | 5-15 minute setup guide |
| `POWERBI_SETUP.md` | Detailed configuration guide |
| `POWERBI_DASHBOARD_DESIGN.md` | Dashboard creation guide |
| `README_DJANGO_POWERBI.md` | Full project documentation |

---

## Support & Troubleshooting

### Common Issues

**Dashboard Not Showing**
- Solution: Run `python powerbi_manage.py check`
- Ensure all credentials are configured

**Connection Errors**
- Solution: Run `python powerbi_manage.py test-connection`
- Check Azure AD permissions are granted
- Verify credentials in `settings.py`

**Data Not Updating**
- Solution: Check Power BI refresh schedule
- Verify dataset connection is active
- Check API endpoint `/api/powerbi-data/`

**Performance Issues**
- Solution: Optimize Power BI visualizations
- Reduce date range in default filters
- Enable Power BI caching

### Getting Help

1. Check `POWERBI_SETUP.md` → Troubleshooting section
2. Run `python powerbi_manage.py test-connection` for diagnostics
3. Check Django logs: `python manage.py runserver`
4. Check browser console: F12 → Console tab

---

## Next Steps

**Choose your path:**

### Path A: Quick Start (5 minutes)
1. Skip to PHASE 1 (Azure AD minimal setup)
2. Use CSV data export
3. Create basic Power BI report
4. Test integration

### Path B: Full Setup (15 minutes)
1. Complete all PHASE 1-3 steps
2. Set up Azure AD fully
3. Create comprehensive dashboard
4. Deploy to production

### Path C: Production (30 minutes)
1. Complete all PHASE 1-7 steps
2. Production security hardening
3. User access setup
4. Monitoring configuration

---

## Success Criteria

✓ Dashboard loads when visiting http://localhost:8000
✓ Power BI report visible in embedded section
✓ Anomaly predictions shown on form
✓ Data exports work (CSV and JSON)
✓ All API endpoints respond correctly
✓ No errors in browser console
✓ Power BI token generates without issues

---

**Status**: [Choose one]
- [ ] Planning Phase
- [ ] Setup In Progress
- [ ] Testing Phase
- [ ] Production Ready
- [ ] Live & Monitoring

**Last Updated**: [Date]
**Next Review**: [Date]

---

**Questions?** Check [POWERBI_SETUP.md](POWERBI_SETUP.md) for detailed instructions!
