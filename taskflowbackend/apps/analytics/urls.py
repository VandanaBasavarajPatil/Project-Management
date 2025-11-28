
"""
URL configuration for analytics app.
"""

from django.urls import path
from .views import AnalyticsViewSet

app_name = 'analytics'

urlpatterns = [
    path('projects/<int:project_id>/analytics/project/', AnalyticsViewSet.as_view({'get': 'project_analytics'}), name='project_analytics'),
    path('projects/<int:project_id>/analytics/user/<int:user_id>/', AnalyticsViewSet.as_view({'get': 'user_productivity'}), name='user_productivity'),
    path('projects/<int:project_id>/analytics/events/', AnalyticsViewSet.as_view({'get': 'behavioral_events'}), name='behavioral_events'),
    path('projects/<int:project_id>/analytics/suggestions/', AnalyticsViewSet.as_view({'get': 'suggestions'}), name='suggestions'),
    path('projects/<int:project_id>/analytics/suggestions/<int:suggestion_id>/read/', AnalyticsViewSet.as_view({'post': 'mark_suggestion_read'}), name='mark_suggestion_read'),
    path('projects/<int:project_id>/analytics/suggestions/<int:suggestion_id>/action/', AnalyticsViewSet.as_view({'post': 'mark_suggestion_actioned'}), name='mark_suggestion_actioned'),
    path('projects/<int:project_id>/analytics/dashboard/', AnalyticsViewSet.as_view({'get': 'dashboard_metrics'}), name='dashboard_metrics'),
    path('projects/<int:project_id>/analytics/trends/', AnalyticsViewSet.as_view({'get': 'trends'}), name='trends'),
]