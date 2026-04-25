"""
URL configuration for the predictions app.
"""
from django.urls import path
from . import views

app_name = 'predictions'

urlpatterns = [
    path('', views.home, name='home'),
    path('api/predict/', views.predict, name='predict'),
    path('api/powerbi-token/', views.get_powerbi_token, name='powerbi_token'),
    path('api/powerbi-data/', views.powerbi_data_export, name='powerbi_data'),
]
