"""
Custom decorators for the TaskFlow application.
"""

import functools
import logging
from datetime import datetime, timedelta
from django.core.cache import cache
from rest_framework.response import Response
from rest_framework import status

logger = logging.getLogger(__name__)


def rate_limit(calls=100, period=3600):
    """
    Decorator to rate limit a view function.
    
    Args:
        calls: Number of calls allowed
        period: Time period in seconds
    """
    def decorator(view_func):
        @functools.wraps(view_func)
        def wrapper(request, *args, **kwargs):
            user_key = f'rate_limit_{request.user.id}_{view_func.__name__}'
            
            # Get current call count
            call_count = cache.get(user_key, 0)
            
            if call_count >= calls:
                return Response(
                    {'detail': f'Rate limit exceeded. Max {calls} calls per {period} seconds.'},
                    status=status.HTTP_429_TOO_MANY_REQUESTS
                )
            
            # Increment and set expiration
            cache.set(user_key, call_count + 1, period)
            
            return view_func(request, *args, **kwargs)
        return wrapper
    return decorator


def log_activity(action_type='ACTION'):
    """
    Decorator to log user activities.
    
    Args:
        action_type: Type of action being logged
    """
    def decorator(view_func):
        @functools.wraps(view_func)
        def wrapper(request, *args, **kwargs):
            user = getattr(request, 'user', None)
            method = request.method
            path = request.path
            
            logger.info(
                f"{action_type}: {method} {path}",
                extra={
                    'user_id': user.id if user and user.is_authenticated else None,
                    'username': user.username if user and user.is_authenticated else None,
                    'ip_address': get_client_ip(request),
                    'method': method,
                    'path': path,
                }
            )
            
            return view_func(request, *args, **kwargs)
        return wrapper
    return decorator


def log_errors(view_func):
    """
    Decorator to log errors in view functions.
    """
    @functools.wraps(view_func)
    def wrapper(request, *args, **kwargs):
        try:
            return view_func(request, *args, **kwargs)
        except Exception as e:
            user = getattr(request, 'user', None)
            logger.error(
                f"Error in {view_func.__name__}: {str(e)}",
                exc_info=True,
                extra={
                    'user_id': user.id if user and user.is_authenticated else None,
                    'path': request.path,
                    'method': request.method,
                }
            )
            raise
    return wrapper


def get_client_ip(request):
    """
    Get client IP address from request.
    """
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        ip = x_forwarded_for.split(',')[0]
    else:
        ip = request.META.get('REMOTE_ADDR')
    return ip