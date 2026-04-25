"""
Utility functions for Power BI integration.
Handles authentication, embed token generation, and configuration.
"""
import requests
import logging
from django.conf import settings
from datetime import datetime

logger = logging.getLogger(__name__)


def get_access_token():
    """
    Get Azure AD access token for Power BI API access.
    
    Returns:
        str: Access token for Power BI API
    """
    config = settings.POWER_BI_CONFIG
    
    if not all([config.get('client_id'), config.get('client_secret'), config.get('tenant_id')]):
        raise ValueError("Power BI credentials not fully configured")
    
    token_url = f"{config['authority_url']}{config['tenant_id']}/oauth2/v2.0/token"
    
    payload = {
        'grant_type': 'client_credentials',
        'client_id': config['client_id'],
        'client_secret': config['client_secret'],
        'scope': config['scope'][0]
    }
    
    try:
        response = requests.post(token_url, data=payload)
        response.raise_for_status()
        return response.json()['access_token']
    except Exception as e:
        logger.error(f"Failed to get access token: {e}")
        raise


def get_powerbi_embed_token():
    """
    Generate a Power BI embed token for frontend embedding.
    
    Returns:
        dict: Contains access_token and expiration info
    """
    access_token = get_access_token()
    config = settings.POWER_BI_CONFIG
    
    # API endpoint to generate embed token
    api_url = "https://api.powerbi.com/v1.0/myorg/reports"
    
    if config.get('report_id'):
        api_url = f"{api_url}/{config['report_id']}/GenerateToken"
    else:
        raise ValueError("Power BI Report ID not configured")
    
    headers = {
        'Authorization': f'Bearer {access_token}',
        'Content-Type': 'application/json'
    }
    
    payload = {
        "accessLevel": "View"
    }
    
    try:
        response = requests.post(api_url, json=payload, headers=headers)
        response.raise_for_status()
        token_response = response.json()
        return {
            'access_token': token_response.get('token'),
            'expires_in': token_response.get('expiration'),
            'report_id': config['report_id']
        }
    except Exception as e:
        logger.error(f"Failed to get embed token: {e}")
        raise


def generate_powerbi_config():
    """
    Generate frontend Power BI configuration object.
    
    Returns:
        dict: Configuration for Power BI Embedded component
    """
    config = settings.POWER_BI_CONFIG
    
    if not config.get('enabled'):
        return None
    
    return {
        'reportId': config.get('report_id'),
        'workspaceId': config.get('workspace_id'),
        'embedUrl': f'https://app.powerbi.com/reportEmbed',
        'permissions': 'View',
    }


def log_powerbi_event(event_type, details=None):
    """
    Log Power BI related events for debugging and monitoring.
    
    Args:
        event_type (str): Type of event (e.g., 'token_generated', 'embed_failed')
        details (dict): Additional event details
    """
    log_message = f"Power BI Event: {event_type}"
    if details:
        log_message += f" - {details}"
    logger.info(log_message)
