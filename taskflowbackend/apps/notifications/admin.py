
"""
Django admin configuration for notifications app.
"""

from django.contrib import admin
from .models import Notification, EmailNotification, NotificationPreference, NotificationTemplate


@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    """Admin configuration for Notification model."""
    list_display = ('title', 'recipient', 'notification_type', 'is_read', 'created_at')
    list_filter = ('notification_type', 'is_read', 'created_at')
    search_fields = ('title', 'recipient__name', 'recipient__email')
    readonly_fields = ('created_at', 'read_at')
    
    fieldsets = (
        ('Recipient', {
            'fields': ('recipient', 'sender')
        }),
        ('Content', {
            'fields': ('title', 'message', 'notification_type')
        }),
        ('Related', {
            'fields': ('project', 'issue')
        }),
        ('Action', {
            'fields': ('action_url',)
        }),
        ('Status', {
            'fields': ('is_read', 'read_at')
        }),
        ('Timestamps', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        }),
    )


@admin.register(EmailNotification)
class EmailNotificationAdmin(admin.ModelAdmin):
    """Admin configuration for EmailNotification model."""
    list_display = ('recipient_email', 'subject', 'status', 'retry_count', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('recipient_email', 'subject')
    readonly_fields = ('created_at', 'sent_at', 'error_message')
    
    fieldsets = (
        ('Recipient', {
            'fields': ('recipient_email', 'recipient_user')
        }),
        ('Email', {
            'fields': ('subject', 'body')
        }),
        ('Status', {
            'fields': ('status', 'retry_count', 'error_message')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'sent_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(NotificationPreference)
class NotificationPreferenceAdmin(admin.ModelAdmin):
    """Admin configuration for NotificationPreference model."""
    list_display = ('user', 'email_digest_enabled', 'quiet_hours_enabled')
    list_filter = ('email_digest_enabled', 'quiet_hours_enabled')
    search_fields = ('user__name', 'user__email')
    readonly_fields = ('updated_at',)
    
    fieldsets = (
        ('User', {
            'fields': ('user',)
        }),
        ('Email Preferences', {
            'fields': (
                'email_on_comment_reply',
                'email_on_issue_assigned',
                'email_on_status_changed',
                'email_on_mention'
            )
        }),
        ('Digest', {
            'fields': ('email_digest_enabled', 'email_digest_time')
        }),
        ('In-App', {
            'fields': ('in_app_notifications_enabled',)
        }),
        ('Quiet Hours', {
            'fields': ('quiet_hours_enabled', 'quiet_hours_start', 'quiet_hours_end')
        }),
        ('Timestamps', {
            'fields': ('updated_at',),
            'classes': ('collapse',)
        }),
    )


@admin.register(NotificationTemplate)
class NotificationTemplateAdmin(admin.ModelAdmin):
    """Admin configuration for NotificationTemplate model."""
    list_display = ('name', 'notification_type', 'created_at')
    list_filter = ('notification_type', 'created_at')
    search_fields = ('name', 'notification_type')
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Template', {
            'fields': ('name', 'notification_type')
        }),
        ('Email', {
            'fields': ('subject_template', 'body_template')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )