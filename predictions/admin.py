"""
Django admin configuration for predictions app.
"""
from django.contrib import admin
from .models import RoutinePrediction


@admin.register(RoutinePrediction)
class RoutinePredictionAdmin(admin.ModelAdmin):
    """Admin interface for viewing routine predictions."""
    
    list_display = ('date', 'wakeup_time', 'steps', 'meals', 'sleep_time', 'is_anomaly', 'created_at')
    list_filter = ('is_anomaly', 'date', 'created_at')
    search_fields = ('date', 'anomaly_reasons')
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Routine Data', {
            'fields': ('date', 'wakeup_time', 'steps', 'meals', 'sleep_time')
        }),
        ('Anomaly Detection', {
            'fields': ('is_anomaly', 'anomaly_reasons')
        }),
        ('Averages (Training Data)', {
            'fields': ('avg_wakeup', 'avg_steps', 'avg_meals', 'avg_sleep'),
            'classes': ('collapse',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    ordering = ('-date',)
