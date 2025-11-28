"""
URL configuration for notifications app.
"""

from django.urls import path
from .views import NotificationViewSet, NotificationPreferenceViewSet, EmailNotificationViewSet

app_name = 'notifications'

urlpatterns = [
    # Notifications
    path('notifications/', NotificationViewSet.as_view({'get': 'list_notifications'}), name='notification_list'),
    path('notifications/<int:pk>/read/', NotificationViewSet.as_view({'post': 'mark_as_read'}), name='mark_as_read'),
    path('notifications/read-all/', NotificationViewSet.as_view({'post': 'mark_all_as_read'}), name='mark_all_as_read'),
    path('notifications/<int:pk>/', NotificationViewSet.as_view({'delete': 'delete_notification'}), name='delete_notification'),
    path('notifications/count/', NotificationViewSet.as_view({'get': 'unread_count'}), name='unread_count'),
    
    # Preferences
    path('notifications/preferences/', NotificationPreferenceViewSet.as_view({'get': 'get_preferences', 'put': 'update_preferences'}), name='preferences'),
    
    # Email
    path('notifications/email/test/', EmailNotificationViewSet.as_view({'post': 'send_test_email'}), name='send_test_email'),
    path('notifications/email/history/', EmailNotificationViewSet.as_view({'get': 'email_history'}), name='email_history'),
    path('notifications/email/digest/', EmailNotificationViewSet.as_view({'get': 'daily_digest'}), name='daily_digest'),
]