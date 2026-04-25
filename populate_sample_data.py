#!/usr/bin/env python
"""
Populate database with sample routine data for Power BI dashboard visualization.
This creates realistic elderly routine records with some anomalies mixed in.

Usage:
    python populate_sample_data.py
"""

import os
import sys
from datetime import datetime, timedelta
from pathlib import Path

# Setup Django
PROJECT_ROOT = Path(__file__).parent
sys.path.insert(0, str(PROJECT_ROOT))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'routine_anomaly.settings')

import django
django.setup()

from predictions.models import RoutinePrediction


def create_sample_data():
    """Create 14 days of sample routine data with anomalies."""
    
    # Clear existing data
    count = RoutinePrediction.objects.count()
    if count > 0:
        response = input(f"Database has {count} records. Clear them? (y/n): ")
        if response.lower() == 'y':
            RoutinePrediction.objects.all().delete()
            print(f"✓ Deleted {count} records")
        else:
            print("Keeping existing data, adding new records")
    
    # Sample data: 14 days with realistic patterns and some anomalies
    sample_records = [
        # Normal days (wake ~7, steps 1000-1500, 3 meals, sleep 8-9 hours)
        {"date": -13, "wakeup": 7.0, "steps": 1200, "meals": 3, "sleep": 8.5, "anomaly_reasons": None},
        {"date": -12, "wakeup": 7.1, "steps": 1350, "meals": 3, "sleep": 8.3, "anomaly_reasons": None},
        {"date": -11, "wakeup": 6.8, "steps": 1100, "meals": 3, "sleep": 8.7, "anomaly_reasons": None},
        {"date": -10, "wakeup": 7.2, "steps": 1420, "meals": 3, "sleep": 8.2, "anomaly_reasons": None},
        
        # ANOMALY: Very early wake (3am), low activity
        {"date": -9, "wakeup": 3.0, "steps": 200, "meals": 1, "sleep": 7.0, "anomaly_reasons": "Very low activity (200 steps vs Normal: ~1200), Skipped meals (1 meals vs Normal: ~3)"},
        
        # Recovery days (back to normal)
        {"date": -8, "wakeup": 7.3, "steps": 1250, "meals": 3, "sleep": 8.4, "anomaly_reasons": None},
        {"date": -7, "wakeup": 6.9, "steps": 1180, "meals": 3, "sleep": 8.6, "anomaly_reasons": None},
        {"date": -6, "wakeup": 7.0, "steps": 1300, "meals": 3, "sleep": 8.1, "anomaly_reasons": None},
        
        # ANOMALY: Low activity day
        {"date": -5, "wakeup": 7.1, "steps": 500, "meals": 2, "sleep": 8.5, "anomaly_reasons": "Very low activity (500 steps vs Normal: ~1200), Skipped meals (2 meals vs Normal: ~3)"},
        
        # Normal days
        {"date": -4, "wakeup": 7.0, "steps": 1450, "meals": 3, "sleep": 8.3, "anomaly_reasons": None},
        {"date": -3, "wakeup": 7.2, "steps": 1320, "meals": 3, "sleep": 8.5, "anomaly_reasons": None},
        {"date": -2, "wakeup": 6.8, "steps": 1200, "meals": 3, "sleep": 8.4, "anomaly_reasons": None},
        
        # ANOMALY: Very late wake, low sleep
        {"date": -1, "wakeup": 9.5, "steps": 800, "meals": 2, "sleep": 6.0, "anomaly_reasons": "Wake up time very late (Normal: ~7.0), Very low activity (800 steps vs Normal: ~1200), Skipped meals (2 meals vs Normal: ~3)"},
        
        # Today - the anomaly you entered
        {"date": 0, "wakeup": 3.0, "steps": 200, "meals": 1, "sleep": 7.0, "anomaly_reasons": "Very low activity (200 steps vs Normal: ~1200), Skipped meals (1 meals vs Normal: ~3)"},
    ]
    
    # Create records in database
    base_date = datetime.now().date()
    created_count = 0
    anomaly_count = 0
    
    for record in sample_records:
        record_date = base_date + timedelta(days=record['date'])
        is_anomaly = record['anomaly_reasons'] is not None
        
        if is_anomaly:
            anomaly_count += 1
        
        RoutinePrediction.objects.create(
            date=record_date,
            wakeup_time=record['wakeup'],
            steps=record['steps'],
            meals=record['meals'],
            sleep_time=record['sleep'],
            is_anomaly=is_anomaly,
            anomaly_reasons=record['anomaly_reasons'],
            # Using reasonable averages
            avg_wakeup=7.0,
            avg_steps=1200,
            avg_meals=3,
            avg_sleep=8.5,
        )
        created_count += 1
    
    print(f"\n✓ Created {created_count} sample records")
    print(f"✓ {anomaly_count} anomalies included")
    print(f"\nNext steps:")
    print(f"  1. Export: python powerbi_manage.py export-csv")
    print(f"  2. Refresh Power BI dataset")
    print(f"  3. View your dashboard - should now show {created_count} bars!")


if __name__ == '__main__':
    create_sample_data()
