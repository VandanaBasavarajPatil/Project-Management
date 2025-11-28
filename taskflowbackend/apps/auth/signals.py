"""
Signals for auth app.
"""

from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth import get_user_model
import logging

User = get_user_model()
logger = logging.getLogger(__name__)


@receiver(post_save, sender=User)
def user_created_signal(sender, instance, created, **kwargs):
    """
    Signal handler for when a new user is created.
    """
    if created:
        logger.info(f"New user created: {instance.email} ({instance.role})")