#!/usr/bin/env python
"""
Power BI Management Utility Script
Handles Power BI configuration, data export, and integration testing.

Usage:
    python powerbi_manage.py check              # Check Power BI configuration
    python powerbi_manage.py export-csv         # Export data to CSV
    python powerbi_manage.py export-json        # Export data to JSON
    python powerbi_manage.py test-connection    # Test Power BI API connection
    python powerbi_manage.py configure          # Interactive configuration
"""

import os
import sys
import json
import csv
from datetime import datetime
from pathlib import Path

# Add project to path
PROJECT_ROOT = Path(__file__).parent
sys.path.insert(0, str(PROJECT_ROOT))

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'routine_anomaly.settings')
import django
django.setup()

from django.conf import settings
from anomaly_detection import detect_anomaly
from predictions.powerbi_utils import get_access_token, get_powerbi_embed_token, generate_powerbi_config


def print_header(title):
    """Print formatted header."""
    print("\n" + "="*80)
    print(f"  {title}")
    print("="*80 + "\n")


def print_success(message):
    """Print success message."""
    print(f"✓ {message}")


def print_error(message):
    """Print error message."""
    print(f"✗ ERROR: {message}")


def check_configuration():
    """Check and display Power BI configuration status."""
    print_header("Power BI Configuration Check")
    
    config = settings.POWER_BI_CONFIG
    
    print("Configuration Status:")
    print(f"  Enabled: {config.get('enabled', False)}")
    print(f"  Tenant ID: {'✓ Set' if config.get('tenant_id') else '✗ Not Set'}")
    print(f"  Client ID: {'✓ Set' if config.get('client_id') else '✗ Not Set'}")
    print(f"  Client Secret: {'✓ Set' if config.get('client_secret') else '✗ Not Set'}")
    print(f"  Workspace ID: {'✓ Set' if config.get('workspace_id') else '✗ Not Set'}")
    print(f"  Dataset ID: {'✓ Set' if config.get('dataset_id') else '✗ Not Set'}")
    print(f"  Report ID: {'✓ Set' if config.get('report_id') else '✗ Not Set'}")
    
    print("\nRequired Fields for Full Integration:")
    required_fields = ['tenant_id', 'client_id', 'client_secret', 'workspace_id', 'report_id']
    missing = [f for f in required_fields if not config.get(f)]
    
    if missing:
        print(f"  ✗ Missing: {', '.join(missing)}")
        print(f"\n  To configure, edit: routine_anomaly/settings.py")
        print(f"  Or run: python powerbi_manage.py configure")
        return False
    else:
        print_success("All required fields are configured!")
        return True


def test_connection():
    """Test Power BI API connection."""
    print_header("Power BI Connection Test")
    
    config = settings.POWER_BI_CONFIG
    
    if not config.get('enabled'):
        print_error("Power BI is disabled in settings")
        return False
    
    if not all([config.get('client_id'), config.get('client_secret'), config.get('tenant_id')]):
        print_error("Incomplete credentials. Run 'python powerbi_manage.py check' for details")
        return False
    
    try:
        print("Testing Azure AD authentication...")
        token = get_access_token()
        print_success(f"Access token generated: {token[:30]}...")
        
        if config.get('report_id'):
            print("\nTesting Power BI embed token generation...")
            embed_data = get_powerbi_embed_token()
            print_success(f"Embed token generated")
            print(f"  Expires in: {embed_data.get('expires_in')}")
            print(f"  Report ID: {embed_data.get('report_id')}")
        else:
            print("\nℹ Note: Report ID not configured, skipping embed token test")
        
        print("\nTesting Power BI configuration...")
        pbi_config = generate_powerbi_config()
        print_success("Power BI configuration generated")
        print(f"  Report ID: {pbi_config.get('reportId')}")
        print(f"  Workspace ID: {pbi_config.get('workspaceId')}")
        
        return True
    
    except Exception as e:
        print_error(f"Connection test failed: {e}")
        return False


def export_to_csv():
    """Export anomaly data to CSV for Power BI."""
    print_header("Export Data to CSV")
    
    try:
        if not os.path.exists("anomaly_model.pkl"):
            print_error("Anomaly model not found. Run 'python train_model.py' first.")
            return False
        
        # Get predictions from database
        from predictions.models import RoutinePrediction
        predictions = RoutinePrediction.objects.all().order_by('-date')
        
        if not predictions.exists():
            print_error("No predictions in database. Submit data via Django form first.")
            print("Go to http://localhost:8000 and analyze some routine data!")
            return False
        
        # Build export data from database
        export_data = []
        anomaly_count = 0
        
        for pred in predictions:
            if pred.is_anomaly:
                anomaly_count += 1
            
            export_data.append({
                'Date': pred.date.isoformat(),
                'WakeupTime': pred.wakeup_time,
                'Steps': pred.steps,
                'Meals': pred.meals,
                'SleepTime': pred.sleep_time,
                'AnomalyDetected': 'Yes' if pred.is_anomaly else 'No',
                'Reasons': pred.anomaly_reasons if pred.anomaly_reasons else 'None',
            })
        
        # Write CSV
        filename = 'powerbi_export.csv'
        with open(filename, 'w', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=export_data[0].keys())
            writer.writeheader()
            writer.writerows(export_data)
        
        print_success(f"Data exported to: {filename}")
        print(f"  Total records: {len(export_data)}")
        print(f"  Anomalies detected: {anomaly_count}")
        print(f"\nTo use in Power BI:")
        print(f"  1. Open Power BI Service")
        print(f"  2. Go to Your Dataset")
        print(f"  3. Click 'Refresh now'")
        print(f"  4. Your dashboard will update with this data!")
        
        return True
    
    except Exception as e:
        print_error(f"Export failed: {e}")
        return False


def export_to_json():
    """Export anomaly data to JSON for Power BI."""
    print_header("Export Data to JSON")
    
    try:
        if not os.path.exists("anomaly_model.pkl"):
            print_error("Anomaly model not found. Run 'python train_model.py' first.")
            return False
        
        # Get predictions from database
        from predictions.models import RoutinePrediction
        predictions = RoutinePrediction.objects.all().order_by('-date')
        
        if not predictions.exists():
            print_error("No predictions in database. Submit data via Django form first.")
            print("Go to http://localhost:8000 and analyze some routine data!")
            return False
        
        # Build export data from database
        export_data = []
        anomaly_count = 0
        
        for pred in predictions:
            if pred.is_anomaly:
                anomaly_count += 1
            
            export_data.append({
                'date': pred.date.isoformat(),
                'wakeupTime': pred.wakeup_time,
                'steps': pred.steps,
                'meals': pred.meals,
                'sleepTime': pred.sleep_time,
                'anomalyDetected': pred.is_anomaly,
                'reasons': pred.anomaly_reasons if pred.anomaly_reasons else 'None',
                'averages': {
                    'avgWakeup': pred.avg_wakeup,
                    'avgSteps': pred.avg_steps,
                    'avgMeals': pred.avg_meals,
                    'avgSleep': pred.avg_sleep,
                }
            })
        
        # Write JSON
        filename = 'powerbi_export.json'
        with open(filename, 'w') as f:
            json.dump({
                'exportDate': datetime.now().isoformat(),
                'totalRecords': len(export_data),
                'anomaliesDetected': anomaly_count,
                'data': export_data
            }, f, indent=2)
        
        print_success(f"Data exported to: {filename}")
        print(f"  Total records: {len(export_data)}")
        print(f"  Anomalies detected: {anomaly_count}")
        print(f"\nTo use in Power BI:")
        print(f"  1. Open Power BI Service")
        print(f"  2. Go to Your Dataset")
        print(f"  3. Click 'Refresh now' to pull from API endpoint")
        print(f"  4. Or manually load this file for static view")
        
        return True
    
    except Exception as e:
        print_error(f"Export failed: {e}")
        return False


def interactive_configuration():
    """Interactive configuration of Power BI settings."""
    print_header("Power BI Interactive Configuration")
    
    config = settings.POWER_BI_CONFIG
    
    print("Leave blank to keep current value. Ctrl+C to cancel.\n")
    
    # Get inputs
    tenant_id = input(f"Tenant ID [{config.get('tenant_id', '')}]: ").strip() or config.get('tenant_id', '')
    client_id = input(f"Client ID [{config.get('client_id', '')}]: ").strip() or config.get('client_id', '')
    client_secret = input(f"Client Secret [{config.get('client_secret', '')}]: ").strip() or config.get('client_secret', '')
    workspace_id = input(f"Workspace ID [{config.get('workspace_id', '')}]: ").strip() or config.get('workspace_id', '')
    dataset_id = input(f"Dataset ID [{config.get('dataset_id', '')}]: ").strip() or config.get('dataset_id', '')
    report_id = input(f"Report ID [{config.get('report_id', '')}]: ").strip() or config.get('report_id', '')
    
    # Show config
    print("\n" + "="*80)
    print("New Configuration:")
    print("="*80)
    print(f"Tenant ID: {tenant_id}")
    print(f"Client ID: {client_id}")
    print(f"Client Secret: {client_secret[:10]}..." if client_secret else "Client Secret: (empty)")
    print(f"Workspace ID: {workspace_id}")
    print(f"Dataset ID: {dataset_id}")
    print(f"Report ID: {report_id}")
    
    confirm = input("\nSave configuration? (y/n): ").strip().lower()
    
    if confirm == 'y':
        # Read settings file
        settings_file = PROJECT_ROOT / 'routine_anomaly' / 'settings.py'
        with open(settings_file, 'r') as f:
            content = f.read()
        
        # Replace configuration (simplified - assumes standard format)
        old_config = f"""POWER_BI_CONFIG = {{
    'enabled': True,
    'workspace_id': '{config.get('workspace_id', '')}',
    'dataset_id': '{config.get('dataset_id', '')}',
    'report_id': '{config.get('report_id', '')}',
    'client_id': '{config.get('client_id', '')}',
    'client_secret': '{config.get('client_secret', '')}',
    'tenant_id': '{config.get('tenant_id', '')}',"""
        
        new_config = f"""POWER_BI_CONFIG = {{
    'enabled': True,
    'workspace_id': '{workspace_id}',
    'dataset_id': '{dataset_id}',
    'report_id': '{report_id}',
    'client_id': '{client_id}',
    'client_secret': '{client_secret}',
    'tenant_id': '{tenant_id}',"""
        
        content = content.replace(old_config, new_config)
        
        with open(settings_file, 'w') as f:
            f.write(content)
        
        print_success("Configuration saved to routine_anomaly/settings.py")
        print("\nRun 'python powerbi_manage.py check' to verify configuration")
    else:
        print("Configuration cancelled")


def main():
    """Main entry point."""
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    
    command = sys.argv[1].lower()
    
    if command == 'check':
        check_configuration()
    elif command == 'test-connection':
        success = test_connection()
        sys.exit(0 if success else 1)
    elif command == 'export-csv':
        success = export_to_csv()
        sys.exit(0 if success else 1)
    elif command == 'export-json':
        success = export_to_json()
        sys.exit(0 if success else 1)
    elif command == 'configure':
        interactive_configuration()
    else:
        print(f"Unknown command: {command}\n")
        print(__doc__)
        sys.exit(1)


if __name__ == '__main__':
    main()
