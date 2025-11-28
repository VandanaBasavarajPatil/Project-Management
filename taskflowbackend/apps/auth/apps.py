"""
App configuration for auth app.
"""

from django.apps import AppConfig


class AuthConfig(AppConfig):
    """Configuration for TaskFlow auth app."""
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.auth'
    verbose_name = 'Authentication'
    
    def ready(self):
        """Import signals when app is ready."""
        import apps.auth.signals  # noqa