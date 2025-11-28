"""
App configuration for board app.
"""

from django.apps import AppConfig


class BoardConfig(AppConfig):
    """Configuration for TaskFlow board app."""
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.board'
    verbose_name = 'Board'