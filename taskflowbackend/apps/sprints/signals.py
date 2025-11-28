"""
Signals for sprints app.
"""

from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from .models import Sprint, SprintReport
import logging

logger = logging.getLogger(__name__)


@receiver(post_save, sender=Sprint)
def sprint_created_signal(sender, instance, created, **kwargs):
    """
    Signal handler for when a new sprint is created.
    """
    if created:
        logger.info(f"New sprint created: {instance.name} ({instance.project.key})")


@receiver(post_save, sender=Sprint)
def sprint_status_changed_signal(sender, instance, created, **kwargs):
    """
    Signal handler for when sprint status changes.
    """
    if not created:
        logger.info(f"Sprint status changed: {instance.name} -> {instance.status}")


@receiver(post_delete, sender=Sprint)
def sprint_deleted_signal(sender, instance, **kwargs):
    """
    Signal handler for when a sprint is deleted.
    """
    logger.info(f"Sprint deleted: {instance.name}")