"""
Views for the predictions app - handles anomaly detection requests and Power BI integration.
"""
from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import csrf_exempt
from django.conf import settings
import json
import os
import logging
from datetime import date

from anomaly_detection import detect_anomaly
from .models import RoutinePrediction
from .powerbi_utils import get_powerbi_embed_token, generate_powerbi_config

logger = logging.getLogger(__name__)


def home(request):
    """Render the home page with anomaly detection form."""
    # Get Power BI configuration
    powerbi_config = None
    if settings.POWER_BI_CONFIG.get('enabled') and settings.POWER_BI_CONFIG.get('client_id'):
        try:
            powerbi_config = generate_powerbi_config()
        except Exception as e:
            logger.warning(f"Could not load Power BI config: {e}")
    
    context = {
        'powerbi_enabled': powerbi_config is not None,
        'powerbi_config': powerbi_config,
    }
    
    return render(request, 'index.html', context)


@csrf_exempt
@require_http_methods(["POST"])
def predict(request):
    """
    API endpoint to detect anomalies based on elderly routine data.
    Expects JSON with: wakeup, steps, meals, sleep
    Saves prediction to database for Power BI visualization.
    """
    if not os.path.exists("anomaly_model.pkl"):
        return JsonResponse({
            "status": "Error",
            "reasons": ["Model not found! Please run `python train_model.py` first."],
            "averages": {}
        }, status=500)

    try:
        data = json.loads(request.body)
        wakeup = float(data.get('wakeup'))
        steps = int(data.get('steps'))
        meals = int(data.get('meals'))
        sleep = float(data.get('sleep'))
    except (json.JSONDecodeError, ValueError, TypeError):
        return JsonResponse({
            "status": "Error",
            "reasons": ["Invalid input formatting. Please check your data."],
            "averages": {}
        }, status=400)

    try:
        status, reasons, averages = detect_anomaly(wakeup, steps, meals, sleep)
        
        # Save prediction to database
        is_anomaly = status == "Anomaly detected"
        RoutinePrediction.objects.create(
            date=date.today(),
            wakeup_time=wakeup,
            steps=steps,
            meals=meals,
            sleep_time=sleep,
            is_anomaly=is_anomaly,
            anomaly_reasons=', '.join(reasons) if reasons else None,
            avg_wakeup=averages.get('wakeup'),
            avg_steps=averages.get('steps'),
            avg_meals=averages.get('meals'),
            avg_sleep=averages.get('sleep'),
        )
        logger.info(f"Saved prediction: {status} - Steps: {steps}, Wake: {wakeup}, Sleep: {sleep}")
        
        return JsonResponse({
            "status": status,
            "reasons": reasons,
            "averages": averages,
            "inputs": {
                "wakeup": wakeup,
                "steps": steps,
                "meals": meals,
                "sleep": sleep
            },
            "saved": True
        })
    except Exception as e:
        logger.error(f"Error during anomaly detection: {e}")
        return JsonResponse({
            "status": "Error",
            "reasons": [f"An error occurred: {str(e)}"],
            "averages": {}
        }, status=500)


def get_powerbi_token(request):
    """
    API endpoint to get Power BI embed token for authenticated access.
    """
    if not settings.POWER_BI_CONFIG.get('enabled'):
        return JsonResponse({
            "error": "Power BI is not enabled"
        }, status=400)

    try:
        token_data = get_powerbi_embed_token()
        return JsonResponse(token_data)
    except Exception as e:
        logger.error(f"Error getting Power BI token: {e}")
        return JsonResponse({
            "error": f"Failed to get Power BI token: {str(e)}"
        }, status=500)


@require_http_methods(["GET"])
def powerbi_data_export(request):
    """
    API endpoint to export anomaly detection data in Power BI-friendly format.
    Reads from database (real predictions, not sample data).
    Can be used with Power BI Web connector or as a data source.
    """
    import csv
    from io import StringIO
    from django.http import HttpResponse
    
    try:
        # Get all predictions from database, ordered by date
        predictions = RoutinePrediction.objects.all().order_by('-date')
        
        if not predictions.exists():
            return JsonResponse({
                "status": "No data",
                "message": "No predictions recorded yet. Submit data via the form first.",
                "count": 0,
                "data": []
            })
        
        # Build export data
        export_data = []
        for pred in predictions:
            export_data.append({
                'Date': pred.date.isoformat(),
                'WakeupTime': pred.wakeup_time,
                'Steps': pred.steps,
                'Meals': pred.meals,
                'SleepTime': pred.sleep_time,
                'AnomalyDetected': 'Yes' if pred.is_anomaly else 'No',
                'AnomalyStatus': 'Anomaly' if pred.is_anomaly else 'Normal',
                'Reasons': pred.anomaly_reasons if pred.anomaly_reasons else 'None',
                'AvgWakeupTime': pred.avg_wakeup or 0,
                'AvgSteps': pred.avg_steps or 0,
                'AvgMeals': pred.avg_meals or 0,
                'AvgSleepTime': pred.avg_sleep or 0,
            })
        
        # Export format based on query parameter
        export_format = request.GET.get('format', 'json').lower()
        
        if export_format == 'csv':
            # Return CSV format
            response = HttpResponse(content_type='text/csv')
            response['Content-Disposition'] = 'attachment; filename="routine_anomaly_data.csv"'
            
            writer = csv.DictWriter(response, fieldnames=export_data[0].keys())
            writer.writeheader()
            writer.writerows(export_data)
            return response
        
        else:  # Default to JSON
            anomaly_count = sum(1 for pred in predictions if pred.is_anomaly)
            return JsonResponse({
                "status": "Success",
                "count": len(export_data),
                "anomalies": anomaly_count,
                "data": export_data
            })
    
    except Exception as e:
        logger.error(f"Error exporting data for Power BI: {e}")
        return JsonResponse({
            "status": "Error",
            "message": f"Failed to export data: {str(e)}"
        }, status=500)
