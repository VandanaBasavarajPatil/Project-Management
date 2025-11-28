"""
Serializers for analytics app.
"""

from rest_framework import serializers
from .models import BehavioralEvent, UserProductivityMetrics, ProjectAnalytics, Suggestion


class BehavioralEventSerializer(serializers.ModelSerializer):
    """
    Serializer for BehavioralEvent model.
    """
    
    class Meta:
        model = BehavioralEvent
        fields = [
            'id',
            'project',
            'user',
            'issue',
            'event_type',
            'metadata',
            'duration_seconds',
            'timestamp',
        ]
        read_only_fields = ['id', 'timestamp']


class UserProductivityMetricsSerializer(serializers.ModelSerializer):
    """
    Serializer for UserProductivityMetrics model.
    """
    
    class Meta:
        model = UserProductivityMetrics
        fields = [
            'id',
            'user',
            'project',
            'date',
            'issues_created',
            'issues_closed',
            'issues_updated',
            'comments_added',
            'active_time_minutes',
            'created_at',
        ]
        read_only_fields = ['id', 'created_at']


class ProjectAnalyticsSerializer(serializers.ModelSerializer):
    """
    Serializer for ProjectAnalytics model.
    """
    
    class Meta:
        model = ProjectAnalytics
        fields = [
            'id',
            'project',
            'total_issues',
            'closed_issues',
            'average_resolution_time',
            'total_members',
            'active_members',
            'average_velocity',
            'defect_rate',
            'updated_at',
        ]
        read_only_fields = ['id', 'updated_at']


class SuggestionSerializer(serializers.ModelSerializer):
    """
    Serializer for Suggestion model.
    """
    
    class Meta:
        model = Suggestion
        fields = [
            'id',
            'project',
            'user',
            'suggestion_type',
            'priority',
            'title',
            'description',
            'recommended_action',
            'is_read',
            'is_actioned',
            'created_at',
            'read_at',
            'actioned_at',
        ]
        read_only_fields = ['id', 'created_at', 'read_at', 'actioned_at']


class DashboardMetricsSerializer(serializers.Serializer):
    """
    Serializer for analytics dashboard metrics.
    """
    total_issues = serializers.IntegerField()
    closed_issues = serializers.IntegerField()
    open_issues = serializers.IntegerField()
    average_resolution_time = serializers.IntegerField()
    team_size = serializers.IntegerField()
    active_team_members = serializers.IntegerField()
    velocity_trend = serializers.ListField()
    issue_trend = serializers.ListField()
    productivity_by_user = serializers.ListField()