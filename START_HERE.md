# 🚀 START HERE - Quick Start Guide

**"I just want to get it running!"**

Here's the minimal path to a working application.

---

## ⚡ 5-Minute Quick Start

### Step 1: Setup (2 min)
```bash
# Create and activate virtual environment
python -m venv venv
venv\Scripts\activate              # Windows
source venv/bin/activate           # macOS/Linux

# Install packages
pip install -r requirements.txt

# Train ML model (IMPORTANT!)
python train_model.py
```

### Step 2: Run Django (1 min)
```bash
python manage.py runserver
```

### Step 3: Open Browser (1 min)
Visit: **http://localhost:8000**

Enter test data and check for anomalies!

---

## 🔧 Automated Setup (Easiest)

### Windows
```bash
setup.bat
```

### macOS/Linux
```bash
./setup.sh
```

Then run:
```bash
python manage.py runserver
```

---

## ✅ Verify It Worked

Run this validation script:
```bash
python validate_setup.py
```

You should see: `✓ All checks passed!`

---

## 🐳 Docker Setup (Alternative)

```bash
docker-compose up
```

Visit: **http://localhost:8000**

---

## 📊 Power BI Setup (Optional)

Skip this if you just want to test the application.

**When ready to add Power BI:**

1. Go to [Azure Portal](https://portal.azure.com)
2. Create Azure AD Application (5 minutes)
3. Get these credentials:
   - Client ID
   - Client Secret
   - Tenant ID
4. Edit `routine_anomaly/settings.py`:
   ```python
   POWER_BI_CONFIG = {
       'enabled': True,
       'client_id': 'your-client-id',
       'client_secret': 'your-client-secret',
       'tenant_id': 'your-tenant-id',
       # ... add workspace_id, report_id when ready
   }
   ```

See [README_DJANGO_POWERBI.md](README_DJANGO_POWERBI.md) for full Power BI setup.

---

## 🆘 Troubleshooting

### "Model not found" error
```bash
python train_model.py
```

### Port 8000 already in use
```bash
python manage.py runserver 8001
```

### ImportError for Django
```bash
pip install -r requirements.txt
```

### Need more help?
See [README_DJANGO_POWERBI.md](README_DJANGO_POWERBI.md) Troubleshooting section

---

## 📚 Documentation Index

Once it's running, here are the docs:

| Document | Purpose |
|----------|---------|
| [INTEGRATION_SUMMARY.md](INTEGRATION_SUMMARY.md) | Overview of what was built |
| [README_DJANGO_POWERBI.md](README_DJANGO_POWERBI.md) | Complete setup & usage guide |
| [MIGRATION_GUIDE.md](MIGRATION_GUIDE.md) | Technical changes (Flask → Django) |
| [QUICK_REFERENCE.md](QUICK_REFERENCE.md) | Common commands & API reference |
| [FILE_INDEX.md](FILE_INDEX.md) | Complete file listing |

---

## 🎯 Next Steps After Setup

1. **Try the app**
   - Enter routine data
   - See anomaly detection results
   - View comparison charts

2. **Explore the code**
   - Check `predictions/views.py` for API logic
   - Look at `templates/index.html` for frontend
   - Review `anomaly_detection.py` for ML

3. **Customize**
   - Modify `static/style.css` for styling
   - Edit `templates/index.html` for layout
   - Add features in `predictions/views.py`

4. **Add Power BI** (optional)
   - Follow setup in [README_DJANGO_POWERBI.md](README_DJANGO_POWERBI.md)
   - Configure credentials
   - See dashboard in app

5. **Deploy** (when ready)
   - Use Docker: `docker build -t app . && docker run -p 8000:8000 app`
   - Or Gunicorn: `pip install gunicorn && gunicorn routine_anomaly.wsgi --workers 4`

---

## 💡 Key Commands to Remember

```bash
# Development
python manage.py runserver

# Training model
python train_model.py

# Verify setup
python validate_setup.py

# Django shell (advanced)
python manage.py shell

# Docker
docker-compose up
```

---

## ✨ What You Get

✅ Full Django application  
✅ Anomaly detection for elderly routines  
✅ Modern web interface  
✅ REST API for predictions  
✅ Power BI integration support  
✅ Charts and visualizations  
✅ Admin panel  
✅ Production-ready code  

---

## 🎉 That's It!

You now have a working Django application with Power BI integration support.

**Start the server and visit http://localhost:8000**

For more information, see the documentation files above.

---

**Questions?** Check [README_DJANGO_POWERBI.md](README_DJANGO_POWERBI.md) for detailed answers.

**Ready to deploy?** See deployment instructions in [QUICK_REFERENCE.md](QUICK_REFERENCE.md).

**Want to learn Django?** Read [MIGRATION_GUIDE.md](MIGRATION_GUIDE.md) to understand the changes.

---

Happy coding! 🚀
