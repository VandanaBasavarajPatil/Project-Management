"""
Serializers for board app.
"""

from rest_framework import serializers
from apps.issues.serializers import IssueListSerializer
from apps.projects.serializers import StatusSerializer
from .models import BoardConfiguration, BoardColumnOrder


class BoardConfigurationSerializer(serializers.ModelSerializer):
    """
    Serializer for BoardConfiguration model.
    """
    
    class Meta:
        model = BoardConfiguration
        fields = [
            'id',
            'project',
            'show_avatars',
            'show_story_points',
            'show_due_dates',
            'show_labels',
            'group_by',
            'card_height',
            'hide_completed',
            'created_at',
            'updated_at',
        ]
        read_only_fields = ['id', 'project', 'created_at', 'updated_at']


class BoardColumnOrderSerializer(serializers.ModelSerializer):
    """
    Serializer for BoardColumnOrder model.
    """
    
    class Meta:
        model = BoardColumnOrder
        fields = [
            'id',
            'project',
            'user',
            'status_order',
            'created_at',
            'updated_at',
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']


class BoardColumnSerializer(serializers.Serializer):
    """
    Serializer for a Kanban board column (status with issues).
    """
    id = serializers.IntegerField()
    name = serializers.CharField(max_length=100)
    color = serializers.CharField(max_length=7)
    category = serializers.CharField(max_length=20)
    display_order = serializers.IntegerField()
    issue_count = serializers.IntegerField()
    total_points = serializers.IntegerField()
    issues = IssueListSerializer(many=True)


class BoardViewSerializer(serializers.Serializer):
    """
    Serializer for complete Kanban board view.
    """
    project_id = serializers.IntegerField()
    project_key = serializers.CharField(max_length=10)
    group_by = serializers.CharField(max_length=20)
    columns = BoardColumnSerializer(many=True)
    configuration = BoardConfigurationSerializer()
    
    # Metadata
    total_issues = serializers.IntegerField()
    total_points = serializers.IntegerField()
    completed_issues = serializers.IntegerField()
    completed_points = serializers.IntegerField()


class IssueMoveSerializer(serializers.Serializer):
    """
    Serializer for moving an issue in the board (drag-drop).
    """
    issue_id = serializers.IntegerField(required=True)
    from_status_id = serializers.IntegerField(required=True)
    to_status_id = serializers.IntegerField(required=True)
    position = serializers.IntegerField(required=False, allow_null=True)


class BulkIssuesMoveSerializer(serializers.Serializer):
    """
    Serializer for bulk moving issues.
    """
    issue_ids = serializers.ListField(child=serializers.IntegerField())
    to_status_id = serializers.IntegerField(required=True)