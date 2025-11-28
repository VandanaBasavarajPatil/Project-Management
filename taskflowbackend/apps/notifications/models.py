

"""
Notification models for TaskFlow.
"""

from django.db import models
from django.contrib.auth import get_user_model
from apps.projects.models import Project
from apps.issues.models import Issue

User = get_user_model()


class Notification(models.Model):
    """
    In-app notifications for users.
    """
    
    class NotificationType(models.TextChoices):
        COMMENT_REPLY = 'COMMENT_REPLY', 'Comment Reply'
        ISSUE_ASSIGNED = 'ISSUE_ASSIGNED', 'Issue Assigned'
        STATUS_CHANGED = 'STATUS_CHANGED', 'Status Changed'
        ISSUE_MENTIONED = 'ISSUE_MENTIONED', 'Issue Mentioned'
        ISSUE_CREATED = 'ISSUE_CREATED', 'Issue Created'
        SPRINT_STARTED = 'SPRINT_STARTED', 'Sprint Started'
        SPRINT_COMPLETED = 'SPRINT_COMPLETED', 'Sprint Completed'
        PROJECT_UPDATED = 'PROJECT_UPDATED', 'Project Updated'
        MEMBER_ADDED = 'MEMBER_ADDED', 'Member Added'
        INVITATION = 'INVITATION', 'Invitation'
    
    recipient = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='notifications',
        help_text='User who receives this notification'
    )
    sender = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='sent_notifications',
        help_text='User who triggered this notification'
    )
    
    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='notifications',
        help_text='Related project'
    )
    issue = models.ForeignKey(
        Issue,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='notifications',
        help_text='Related issue'
    )
    
    notification_type = models.CharField(
        max_length=30,
        choices=NotificationType.choices,
        help_text='Type of notification'
    )
    
    title = models.CharField(
        max_length=255,
        help_text='Notification title'
    )
    message = models.TextField(
        help_text='Notification message'
    )
    
    # Action link
    action_url = models.URLField(
        blank=True,
        null=True,
        help_text='URL to navigate to'
    )
    
    # Status
    is_read = models.BooleanField(
        default=False,
        help_text='Whether notification has been read'
    )
    read_at = models.DateTimeField(
        null=True,
        blank=True,
        help_text='When notification was read'
    )
    
    created_at = models.DateTimeField(
        auto_now_add=True,
        help_text='When notification was created'
    )
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Notification'
        verbose_name_plural = 'Notifications'
        indexes = [
            models.Index(fields=['recipient', '-created_at']),
            models.Index(fields=['is_read']),
        ]
    
    def __str__(self):
        return f"{self.title} - {self.recipient.name}"
    
    def mark_as_read(self):
        """Mark notification as read."""
        if not self.is_read:
            self.is_read = True
            self.read_at = models.functions.Now()
            self.save()


class EmailNotification(models.Model):
    """
    Email notification queue.
    """
    
    class EmailStatus(models.TextChoices):
        PENDING = 'PENDING', 'Pending'
        SENT = 'SENT', 'Sent'
        FAILED = 'FAILED', 'Failed'
        BOUNCED = 'BOUNCED', 'Bounced'
    
    recipient_email = models.EmailField(
        help_text='Recipient email address'
    )
    recipient_user = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='email_notifications',
        help_text='Recipient user if available'
    )
    
    subject = models.CharField(
        max_length=255,
        help_text='Email subject'
    )
    body = models.TextField(
        help_text='Email body (HTML)'
    )
    
    status = models.CharField(
        max_length=20,
        choices=EmailStatus.choices,
        default=EmailStatus.PENDING,
        help_text='Email delivery status'
    )
    
    retry_count = models.PositiveIntegerField(
        default=0,
        help_text='Number of delivery attempts'
    )
    error_message = models.TextField(
        blank=True,
        null=True,
        help_text='Error message if failed'
    )
    
    created_at = models.DateTimeField(
        auto_now_add=True,
        help_text='When email was queued'
    )
    sent_at = models.DateTimeField(
        null=True,
        blank=True,
        help_text='When email was sent'
    )
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Email Notification'
        verbose_name_plural = 'Email Notifications'
        indexes = [
            models.Index(fields=['status', 'created_at']),
            models.Index(fields=['recipient_email']),
        ]
    
    def __str__(self):
        return f"{self.subject} - {self.recipient_email}"


class NotificationPreference(models.Model):
    """
    User notification preferences.
    """
    
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='notification_preference',
        help_text='User these preferences belong to'
    )
    
    # Email preferences
    email_on_comment_reply = models.BooleanField(
        default=True,
        help_text='Send email when someone replies to my comment'
    )
    email_on_issue_assigned = models.BooleanField(
        default=True,
        help_text='Send email when issue is assigned to me'
    )
    email_on_status_changed = models.BooleanField(
        default=True,
        help_text='Send email when issue status changes'
    )
    email_on_mention = models.BooleanField(
        default=True,
        help_text='Send email when mentioned'
    )
    
    email_digest_enabled = models.BooleanField(
        default=True,
        help_text='Send daily digest email'
    )
    email_digest_time = models.TimeField(
        default='09:00',
        help_text='Time to send daily digest'
    )
    
    # In-app preferences
    in_app_notifications_enabled = models.BooleanField(
        default=True,
        help_text='Show in-app notifications'
    )
    
    # Quiet hours
    quiet_hours_enabled = models.BooleanField(
        default=False,
        help_text='Enable quiet hours'
    )
    quiet_hours_start = models.TimeField(
        null=True,
        blank=True,
        help_text='Quiet hours start time'
    )
    quiet_hours_end = models.TimeField(
        null=True,
        blank=True,
        help_text='Quiet hours end time'
    )
    
    updated_at = models.DateTimeField(
        auto_now=True,
        help_text='When preferences were last updated'
    )
    
    class Meta:
        verbose_name = 'Notification Preference'
        verbose_name_plural = 'Notification Preferences'
    
    def __str__(self):
        return f"Preferences - {self.user.name}"


class NotificationTemplate(models.Model):
    """
    Email template for notifications.
    """
    
    name = models.CharField(
        max_length=100,
        unique=True,
        help_text='Template name'
    )
    notification_type = models.CharField(
        max_length=30,
        help_text='Type of notification this template is for'
    )
    
    subject_template = models.CharField(
        max_length=255,
        help_text='Email subject template'
    )
    body_template = models.TextField(
        help_text='Email body template (HTML with {{ variables }})'
    )
    
    created_at = models.DateTimeField(
        auto_now_add=True,
        help_text='When template was created'
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        help_text='When template was last updated'
    )
    
    class Meta:
        verbose_name = 'Notification Template'
        verbose_name_plural = 'Notification Templates'
    
    def __str__(self):
        return self.name