"""
Serializers for sprints app.
"""

from rest_framework import serializers
from .models import Sprint, SprintReport


class SprintReportSerializer(serializers.ModelSerializer):
    """
    Serializer for SprintReport model.
    """
    
    class Meta:
        model = SprintReport
        fields = [
            'id',
            'sprint',
            'total_issues',
            'completed_issues',
            'in_progress_issues',
            'blocked_issues',
            'total_points',
            'completed_points',
            'remaining_points',
            'planned_velocity',
            'actual_velocity',
            'total_hours',
            'logged_hours',
            'defects_found',
            'defects_fixed',
            'notes',
            'created_at',
            'updated_at',
        ]
        read_only_fields = [
            'id',
            'sprint',
            'created_at',
            'updated_at',
        ]


class SprintListSerializer(serializers.ModelSerializer):
    """
    Serializer for listing sprints (minimal fields).
    """
    duration_days = serializers.IntegerField(read_only=True)
    remaining_days = serializers.IntegerField(read_only=True)
    completion_percentage = serializers.SerializerMethodField()
    issue_count = serializers.SerializerMethodField()
    
    class Meta:
        model = Sprint
        fields = [
            'id',
            'name',
            'status',
            'is_active',
            'start_date',
            'end_date',
            'duration_days',
            'remaining_days',
            'planned_points',
            'completed_points',
            'velocity',
            'completion_percentage',
            'issue_count',
            'created_at',
        ]
        read_only_fields = [
            'id',
            'duration_days',
            'remaining_days',
            'completion_percentage',
            'issue_count',
            'created_at',
        ]
    
    def get_completion_percentage(self, obj):
        """Get sprint completion percentage."""
        return obj.completion_percentage
    
    def get_issue_count(self, obj):
        """Get count of issues in sprint."""
        return obj.issues.count()


class SprintDetailSerializer(serializers.ModelSerializer):
    """
    Serializer for sprint detail view with full relationships.
    """
    duration_days = serializers.IntegerField(read_only=True)
    remaining_days = serializers.IntegerField(read_only=True)
    burn_down_rate = serializers.FloatField(read_only=True)
    completion_percentage = serializers.SerializerMethodField()
    
    report = SprintReportSerializer(read_only=True)
    issue_ids = serializers.SerializerMethodField()
    issue_count = serializers.SerializerMethodField()
    completed_issue_count = serializers.SerializerMethodField()
    
    class Meta:
        model = Sprint
        fields = [
            'id',
            'project',
            'name',
            'description',
            'status',
            'is_active',
            'start_date',
            'end_date',
            'duration_days',
            'remaining_days',
            'burn_down_rate',
            'goal',
            'planned_points',
            'committed_points',
            'completed_points',
            'velocity',
            'completion_percentage',
            'report',
            'issue_ids',
            'issue_count',
            'completed_issue_count',
            'created_at',
            'updated_at',
            'started_at',
            'completed_at',
        ]
        read_only_fields = [
            'id',
            'project',
            'duration_days',
            'remaining_days',
            'burn_down_rate',
            'completion_percentage',
            'report',
            'issue_ids',
            'issue_count',
            'completed_issue_count',
            'created_at',
            'updated_at',
            'started_at',
            'completed_at',
        ]
    
    def get_completion_percentage(self, obj):
        """Get sprint completion percentage."""
        return obj.completion_percentage
    
    def get_issue_ids(self, obj):
        """Get list of issue IDs in sprint."""
        return list(obj.issues.values_list('id', flat=True))
    
    def get_issue_count(self, obj):
        """Get count of issues in sprint."""
        return obj.issues.count()
    
    def get_completed_issue_count(self, obj):
        """Get count of completed issues."""
        return obj.issues.filter(is_resolved=True).count()


class SprintCreateSerializer(serializers.ModelSerializer):
    """
    Serializer for creating new sprints.
    """
    
    class Meta:
        model = Sprint
        fields = [
            'name',
            'description',
            'start_date',
            'end_date',
            'goal',
            'planned_points',
        ]


class SprintUpdateSerializer(serializers.ModelSerializer):
    """
    Serializer for updating sprints.
    """
    
    class Meta:
        model = Sprint
        fields = [
            'name',
            'description',
            'start_date',
            'end_date',
            'goal',
            'planned_points',
            'committed_points',
        ]


class SprintActionSerializer(serializers.Serializer):
    """
    Serializer for sprint actions (start, complete, close).
    """
    action = serializers.ChoiceField(
        choices=['start', 'complete', 'close'],
        required=True
    )


class AddIssuesToSprintSerializer(serializers.Serializer):
    """
    Serializer for adding issues to sprint.
    """
    issue_ids = serializers.ListField(
        child=serializers.IntegerField(),
        required=True
    )


class RemoveIssuesFromSprintSerializer(serializers.Serializer):
    """
    Serializer for removing issues from sprint.
    """
    issue_ids = serializers.ListField(
        child=serializers.IntegerField(),
        required=True
    )