"""
App configuration for projects app.
"""

from django.apps import AppConfig


class ProjectsConfig(AppConfig):
    """Configuration for TaskFlow projects app."""
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.projects'
    verbose_name = 'Projects'
    
    def ready(self):
        """Import signals when app is ready."""
        import apps.projects.signals  # noqa