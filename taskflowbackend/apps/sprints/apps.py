"""
App configuration for sprints app.
"""

from django.apps import AppConfig


class SprintsConfig(AppConfig):
    """Configuration for TaskFlow sprints app."""
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.sprints'
    verbose_name = 'Sprints'
    
    def ready(self):
        """Import signals when app is ready."""
        import apps.sprints.signals  # noqa