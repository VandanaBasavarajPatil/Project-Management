
"""
Views for notifications app.
"""

from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404
from django.utils import timezone
from django.db.models import Q
from datetime import timedelta

from .models import Notification, EmailNotification, NotificationPreference, NotificationTemplate
from .serializers import (
    NotificationSerializer,
    EmailNotificationSerializer,
    NotificationPreferenceSerializer,
    NotificationTemplateSerializer,
    MarkAsReadSerializer,
    BulkMarkAsReadSerializer,
)


class NotificationViewSet(viewsets.ViewSet):
    """
    ViewSet for managing notifications.
    """
    permission_classes = [IsAuthenticated]
    
    @action(
        detail=False,
        methods=['GET'],
        permission_classes=[IsAuthenticated],
        url_path='',
        url_name='notification_list'
    )
    def list_notifications(self, request):
        """
        Get user's notifications.
        """
        notifications = Notification.objects.filter(
            recipient=request.user
        ).select_related('sender', 'project', 'issue')
        
        # Filter by read status if provided
        is_read = request.query_params.get('is_read')
        if is_read is not None:
            is_read = is_read.lower() == 'true'
            notifications = notifications.filter(is_read=is_read)
        
        # Filter by notification type if provided
        notification_type = request.query_params.get('type')
        if notification_type:
            notifications = notifications.filter(notification_type=notification_type)
        
        # Pagination
        limit = int(request.query_params.get('limit', 20))
        offset = int(request.query_params.get('offset', 0))
        
        total = notifications.count()
        notifications = notifications[offset:offset+limit]
        
        serializer = NotificationSerializer(notifications, many=True)
        return Response({
            'count': total,
            'limit': limit,
            'offset': offset,
            'results': serializer.data
        }, status=status.HTTP_200_OK)
    
    @action(
        detail=True,
        methods=['POST'],
        permission_classes=[IsAuthenticated],
        url_path='read',
        url_name='mark_as_read'
    )
    def mark_as_read(self, request, pk=None):
        """
        Mark a notification as read.
        """
        try:
            notification = Notification.objects.get(
                id=pk,
                recipient=request.user
            )
        except Notification.DoesNotExist:
            return Response(
                {'error': 'Notification not found'},
                status=status.HTTP_404_NOT_FOUND
            )
        
        notification.mark_as_read()
        serializer = NotificationSerializer(notification)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    @action(
        detail=False,
        methods=['POST'],
        permission_classes=[IsAuthenticated],
        url_path='read-all',
        url_name='mark_all_as_read'
    )
    def mark_all_as_read(self, request):
        """
        Mark all notifications as read for user.
        """
        updated = Notification.objects.filter(
            recipient=request.user,
            is_read=False
        ).update(
            is_read=True,
            read_at=timezone.now()
        )
        
        return Response({
            'message': f'{updated} notifications marked as read',
            'updated_count': updated
        }, status=status.HTTP_200_OK)
    
    @action(
        detail=True,
        methods=['DELETE'],
        permission_classes=[IsAuthenticated],
        url_path='',
        url_name='delete_notification'
    )
    def delete_notification(self, request, pk=None):
        """
        Delete a notification.
        """
        try:
            notification = Notification.objects.get(
                id=pk,
                recipient=request.user
            )
            notification.delete()
            return Response(
                {'message': 'Notification deleted successfully'},
                status=status.HTTP_200_OK
            )
        except Notification.DoesNotExist:
            return Response(
                {'error': 'Notification not found'},
                status=status.HTTP_404_NOT_FOUND
            )
    
    @action(
        detail=False,
        methods=['GET'],
        permission_classes=[IsAuthenticated],
        url_path='count',
        url_name='unread_count'
    )
    def unread_count(self, request):
        """
        Get count of unread notifications.
        """
        count = Notification.objects.filter(
            recipient=request.user,
            is_read=False
        ).count()
        
        return Response({
            'unread_count': count
        }, status=status.HTTP_200_OK)


class NotificationPreferenceViewSet(viewsets.ViewSet):
    """
    ViewSet for managing notification preferences.
    """
    permission_classes = [IsAuthenticated]
    
    @action(
        detail=False,
        methods=['GET'],
        permission_classes=[IsAuthenticated],
        url_path='',
        url_name='preference_detail'
    )
    def get_preferences(self, request):
        """
        Get user's notification preferences.
        """
        preferences, created = NotificationPreference.objects.get_or_create(
            user=request.user
        )
        serializer = NotificationPreferenceSerializer(preferences)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    @action(
        detail=False,
        methods=['PUT'],
        permission_classes=[IsAuthenticated],
        url_path='',
        url_name='preference_update'
    )
    def update_preferences(self, request):
        """
        Update user's notification preferences.
        """
        preferences, created = NotificationPreference.objects.get_or_create(
            user=request.user
        )
        
        serializer = NotificationPreferenceSerializer(
            preferences,
            data=request.data,
            partial=True
        )
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class EmailNotificationViewSet(viewsets.ViewSet):
    """
    ViewSet for managing email notifications.
    """
    permission_classes = [IsAuthenticated]
    
    @action(
        detail=False,
        methods=['POST'],
        permission_classes=[IsAuthenticated],
        url_path='test',
        url_name='send_test'
    )
    def send_test_email(self, request):
        """
        Send a test email notification.
        """
        from .tasks import send_test_email_task
        
        # Queue test email
        send_test_email_task.delay(request.user.id)
        
        return Response({
            'message': 'Test email queued for sending'
        }, status=status.HTTP_200_OK)
    
    @action(
        detail=False,
        methods=['GET'],
        permission_classes=[IsAuthenticated],
        url_path='history',
        url_name='email_history'
    )
    def email_history(self, request):
        """
        Get user's email notification history.
        """
        emails = EmailNotification.objects.filter(
            recipient_user=request.user
        ).order_by('-created_at')
        
        # Pagination
        limit = int(request.query_params.get('limit', 20))
        offset = int(request.query_params.get('offset', 0))
        
        total = emails.count()
        emails = emails[offset:offset+limit]
        
        serializer = EmailNotificationSerializer(emails, many=True)
        return Response({
            'count': total,
            'limit': limit,
            'offset': offset,
            'results': serializer.data
        }, status=status.HTTP_200_OK)
    
    @action(
        detail=False,
        methods=['GET'],
        permission_classes=[IsAuthenticated],
        url_path='digest',
        url_name='daily_digest'
    )
    def daily_digest(self, request):
        """
        Get daily digest of notifications.
        """
        from .tasks import generate_daily_digest_task
        
        # Queue digest generation
        digest_data = generate_daily_digest_task.delay(request.user.id)
        
        return Response({
            'message': 'Daily digest is being generated',
            'task_id': str(digest_data.id) if hasattr(digest_data, 'id') else None
        }, status=status.HTTP_200_OK)