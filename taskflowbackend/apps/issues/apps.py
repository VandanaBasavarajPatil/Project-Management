"""
App configuration for issues app.
"""

from django.apps import AppConfig


class IssuesConfig(AppConfig):
    """Configuration for TaskFlow issues app."""
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.issues'
    verbose_name = 'Issues'
    
    def ready(self):
        """Import signals when app is ready."""
        import apps.issues.signals  # noqa