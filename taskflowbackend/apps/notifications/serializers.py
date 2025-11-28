"""
Serializers for notifications app.
"""

from rest_framework import serializers
from .models import Notification, EmailNotification, NotificationPreference, NotificationTemplate


class NotificationSerializer(serializers.ModelSerializer):
    """
    Serializer for Notification model.
    """
    sender_name = serializers.CharField(source='sender.name', read_only=True, allow_null=True)
    sender_avatar = serializers.URLField(source='sender.avatar_url', read_only=True, allow_null=True)
    
    class Meta:
        model = Notification
        fields = [
            'id',
            'recipient',
            'sender',
            'sender_name',
            'sender_avatar',
            'project',
            'issue',
            'notification_type',
            'title',
            'message',
            'action_url',
            'is_read',
            'read_at',
            'created_at',
        ]
        read_only_fields = [
            'id',
            'recipient',
            'sender',
            'sender_name',
            'sender_avatar',
            'created_at',
            'read_at',
        ]


class EmailNotificationSerializer(serializers.ModelSerializer):
    """
    Serializer for EmailNotification model.
    """
    
    class Meta:
        model = EmailNotification
        fields = [
            'id',
            'recipient_email',
            'recipient_user',
            'subject',
            'body',
            'status',
            'retry_count',
            'error_message',
            'created_at',
            'sent_at',
        ]
        read_only_fields = [
            'id',
            'created_at',
            'sent_at',
            'error_message',
        ]


class NotificationPreferenceSerializer(serializers.ModelSerializer):
    """
    Serializer for NotificationPreference model.
    """
    
    class Meta:
        model = NotificationPreference
        fields = [
            'id',
            'user',
            'email_on_comment_reply',
            'email_on_issue_assigned',
            'email_on_status_changed',
            'email_on_mention',
            'email_digest_enabled',
            'email_digest_time',
            'in_app_notifications_enabled',
            'quiet_hours_enabled',
            'quiet_hours_start',
            'quiet_hours_end',
            'updated_at',
        ]
        read_only_fields = ['id', 'user', 'updated_at']


class NotificationTemplateSerializer(serializers.ModelSerializer):
    """
    Serializer for NotificationTemplate model.
    """
    
    class Meta:
        model = NotificationTemplate
        fields = [
            'id',
            'name',
            'notification_type',
            'subject_template',
            'body_template',
            'created_at',
            'updated_at',
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']


class MarkAsReadSerializer(serializers.Serializer):
    """
    Serializer for marking notification as read.
    """
    notification_id = serializers.IntegerField(required=True)


class BulkMarkAsReadSerializer(serializers.Serializer):
    """
    Serializer for bulk marking notifications as read.
    """
    notification_ids = serializers.ListField(
        child=serializers.IntegerField(),
        required=True
    )