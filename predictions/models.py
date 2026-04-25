"""
Models for the predictions app.
Stores elderly routine predictions and anomaly detection results.
"""
from django.db import models
from datetime import date


class RoutinePrediction(models.Model):
    """
    Stores routine data and anomaly detection results.
    This data is used by Power BI dashboard for visualization.
    """
    date = models.DateField(default=date.today, help_text="Date of routine record")
    wakeup_time = models.FloatField(help_text="Wake-up time in 24-hour format (e.g., 7.5 for 7:30 AM)")
    steps = models.IntegerField(help_text="Number of steps taken")
    meals = models.IntegerField(help_text="Number of meals consumed")
    sleep_time = models.FloatField(help_text="Sleep time in hours")
    
    is_anomaly = models.BooleanField(default=False, help_text="True if anomaly detected")
    anomaly_reasons = models.TextField(blank=True, null=True, help_text="Comma-separated reasons for anomaly")
    
    avg_wakeup = models.FloatField(null=True, blank=True, help_text="Average wake-up time from training data")
    avg_steps = models.IntegerField(null=True, blank=True, help_text="Average steps from training data")
    avg_meals = models.IntegerField(null=True, blank=True, help_text="Average meals from training data")
    avg_sleep = models.FloatField(null=True, blank=True, help_text="Average sleep from training data")
    
    created_at = models.DateTimeField(auto_now_add=True, help_text="When this record was created")
    updated_at = models.DateTimeField(auto_now=True, help_text="When this record was last updated")
    
    class Meta:
        ordering = ['-date']
        verbose_name_plural = "Routine Predictions"
        indexes = [
            models.Index(fields=['-date']),
            models.Index(fields=['is_anomaly']),
        ]
    
    def __str__(self):
        status = "Anomaly" if self.is_anomaly else "Normal"
        return f"{self.date} - {status} ({self.steps} steps)"
