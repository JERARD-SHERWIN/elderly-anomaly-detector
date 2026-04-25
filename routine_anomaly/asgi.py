"""
ASGI config for routine_anomaly project.
"""

import os

from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'routine_anomaly.settings')

application = get_asgi_application()
