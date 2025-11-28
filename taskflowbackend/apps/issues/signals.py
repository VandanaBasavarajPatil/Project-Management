"""
Signals for issues app.
"""

from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from .models import Issue, Comment, Attachment, ActivityLog
import logging

logger = logging.getLogger(__name__)


@receiver(post_save, sender=Issue)
def issue_created_signal(sender, instance, created, **kwargs):
    """
    Signal handler for when a new issue is created.
    """
    if created:
        logger.info(f"New issue created: {instance.key} - {instance.title}")


@receiver(post_save, sender=Issue)
def issue_status_changed_signal(sender, instance, created, **kwargs):
    """
    Signal handler for when issue status changes.
    """
    if not created:
        logger.info(f"Issue status changed: {instance.key} -> {instance.status}")


@receiver(post_save, sender=Comment)
def comment_created_signal(sender, instance, created, **kwargs):
    """
    Signal handler for when a new comment is created.
    """
    if created:
        logger.info(f"New comment on {instance.issue.key} by {instance.author.name}")


@receiver(post_delete, sender=Issue)
def issue_deleted_signal(sender, instance, **kwargs):
    """
    Signal handler for when an issue is deleted.
    """
    logger.info(f"Issue deleted: {instance.key}")