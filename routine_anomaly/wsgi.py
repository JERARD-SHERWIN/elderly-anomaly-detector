"""
WSGI config for routine_anomaly project.
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'routine_anomaly.settings')

application = get_wsgi_application()
