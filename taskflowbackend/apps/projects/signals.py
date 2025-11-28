"""
Signals for projects app.
"""

from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from .models import Project, Status
import logging

logger = logging.getLogger(__name__)


@receiver(post_save, sender=Project)
def project_created_signal(sender, instance, created, **kwargs):
    """
    Signal handler for when a new project is created.
    """
    if created:
        logger.info(f"New project created: {instance.name} ({instance.key})")


@receiver(post_delete, sender=Project)
def project_deleted_signal(sender, instance, **kwargs):
    """
    Signal handler for when a project is deleted.
    """
    logger.info(f"Project deleted: {instance.name} ({instance.key})")