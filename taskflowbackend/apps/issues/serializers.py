"""
Serializers for issues app.
"""

from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import Issue, Comment, Attachment, Label, ActivityLog

User = get_user_model()


class LabelSerializer(serializers.ModelSerializer):
    """
    Serializer for Label model.
    """
    
    class Meta:
        model = Label
        fields = [
            'id',
            'name',
            'color',
            'created_at',
        ]
        read_only_fields = ['id', 'created_at']


class CommentSerializer(serializers.ModelSerializer):
    """
    Serializer for Comment model.
    """
    author_name = serializers.CharField(source='author.name', read_only=True)
    author_avatar = serializers.URLField(source='author.avatar_url', read_only=True)
    
    class Meta:
        model = Comment
        fields = [
            'id',
            'issue',
            'author',
            'author_name',
            'author_avatar',
            'content',
            'is_edited',
            'created_at',
            'updated_at',
        ]
        read_only_fields = ['id', 'issue', 'author', 'author_name', 'author_avatar', 'created_at', 'updated_at']


class AttachmentSerializer(serializers.ModelSerializer):
    """
    Serializer for Attachment model.
    """
    uploaded_by_name = serializers.CharField(source='uploaded_by.name', read_only=True)
    file_url = serializers.SerializerMethodField()
    
    class Meta:
        model = Attachment
        fields = [
            'id',
            'issue',
            'file',
            'file_url',
            'original_filename',
            'file_size',
            'file_type',
            'uploaded_by',
            'uploaded_by_name',
            'uploaded_at',
        ]
        read_only_fields = [
            'id',
            'issue',
            'file_url',
            'file_size',
            'file_type',
            'uploaded_by',
            'uploaded_by_name',
            'uploaded_at',
        ]
    
    def get_file_url(self, obj):
        """Get full URL for the file."""
        request = self.context.get('request')
        if request and obj.file:
            return request.build_absolute_uri(obj.file.url)
        return None


class ActivityLogSerializer(serializers.ModelSerializer):
    """
    Serializer for ActivityLog model.
    """
    user_name = serializers.CharField(source='user.name', read_only=True)
    action_display = serializers.CharField(source='get_action_type_display', read_only=True)
    
    class Meta:
        model = ActivityLog
        fields = [
            'id',
            'issue',
            'user',
            'user_name',
            'action_type',
            'action_display',
            'from_value',
            'to_value',
            'description',
            'timestamp',
        ]
        read_only_fields = fields


class IssueListSerializer(serializers.ModelSerializer):
    """
    Serializer for listing issues (minimal fields).
    """
    assignee_name = serializers.CharField(source='assignee.name', read_only=True, allow_null=True)
    assignee_avatar = serializers.URLField(source='assignee.avatar_url', read_only=True, allow_null=True)
    status_name = serializers.CharField(source='status.name', read_only=True, allow_null=True)
    status_color = serializers.CharField(source='status.color', read_only=True, allow_null=True)
    priority_display = serializers.CharField(source='get_priority_display', read_only=True)
    type_display = serializers.CharField(source='get_issue_type_display', read_only=True)
    
    class Meta:
        model = Issue
        fields = [
            'id',
            'key',
            'title',
            'issue_type',
            'type_display',
            'priority',
            'priority_display',
            'status',
            'status_name',
            'status_color',
            'assignee',
            'assignee_name',
            'assignee_avatar',
            'sprint',
            'due_date',
            'story_points',
            'created_at',
        ]
        read_only_fields = [
            'id',
            'key',
            'type_display',
            'priority_display',
            'status_name',
            'status_color',
            'assignee_name',
            'assignee_avatar',
            'created_at',
        ]


class IssueDetailSerializer(serializers.ModelSerializer):
    """
    Serializer for issue detail view with full relationships.
    """
    reporter_name = serializers.CharField(source='reporter.name', read_only=True, allow_null=True)
    reporter_avatar = serializers.URLField(source='reporter.avatar_url', read_only=True, allow_null=True)
    assignee_name = serializers.CharField(source='assignee.name', read_only=True, allow_null=True)
    assignee_avatar = serializers.URLField(source='assignee.avatar_url', read_only=True, allow_null=True)
    status_name = serializers.CharField(source='status.name', read_only=True, allow_null=True)
    status_color = serializers.CharField(source='status.color', read_only=True, allow_null=True)
    priority_display = serializers.CharField(source='get_priority_display', read_only=True)
    type_display = serializers.CharField(source='get_issue_type_display', read_only=True)
    
    labels = LabelSerializer(many=True, read_only=True)
    comments = CommentSerializer(many=True, read_only=True)
    attachments = AttachmentSerializer(many=True, read_only=True)
    activity_logs = ActivityLogSerializer(many=True, read_only=True)
    
    comment_count = serializers.SerializerMethodField()
    attachment_count = serializers.SerializerMethodField()
    
    class Meta:
        model = Issue
        fields = [
            'id',
            'key',
            'title',
            'description',
            'issue_type',
            'type_display',
            'priority',
            'priority_display',
            'status',
            'status_name',
            'status_color',
            'project',
            'reporter',
            'reporter_name',
            'reporter_avatar',
            'assignee',
            'assignee_name',
            'assignee_avatar',
            'labels',
            'sprint',
            'parent_issue',
            'story_points',
            'estimated_hours',
            'actual_hours',
            'start_date',
            'due_date',
            'is_resolved',
            'resolution_date',
            'comments',
            'attachments',
            'activity_logs',
            'comment_count',
            'attachment_count',
            'created_at',
            'updated_at',
        ]
        read_only_fields = [
            'id',
            'key',
            'project',
            'reporter',
            'reporter_name',
            'reporter_avatar',
            'type_display',
            'priority_display',
            'status_name',
            'status_color',
            'labels',
            'comments',
            'attachments',
            'activity_logs',
            'comment_count',
            'attachment_count',
            'created_at',
            'updated_at',
        ]
    
    def get_comment_count(self, obj):
        """Get count of comments."""
        return obj.comments.count()
    
    def get_attachment_count(self, obj):
        """Get count of attachments."""
        return obj.attachments.count()


class IssueCreateSerializer(serializers.ModelSerializer):
    """
    Serializer for creating new issues.
    """
    
    class Meta:
        model = Issue
        fields = [
            'title',
            'description',
            'issue_type',
            'priority',
            'assignee',
            'story_points',
            'estimated_hours',
            'start_date',
            'due_date',
            'sprint',
            'parent_issue',
        ]
    
    def create(self, validated_data):
        """Create issue with project and reporter."""
        request = self.context.get('request')
        project_id = self.context.get('project_id')
        
        issue = Issue.objects.create(
            project_id=project_id,
            reporter=request.user,
            **validated_data
        )
        
        return issue


class IssueUpdateSerializer(serializers.ModelSerializer):
    """
    Serializer for updating issues.
    """
    
    class Meta:
        model = Issue
        fields = [
            'title',
            'description',
            'priority',
            'status',
            'assignee',
            'story_points',
            'estimated_hours',
            'actual_hours',
            'start_date',
            'due_date',
            'sprint',
        ]


class IssueStatusChangeSerializer(serializers.Serializer):
    """
    Serializer for changing issue status.
    """
    status_id = serializers.IntegerField(required=True)
    
    def validate_status_id(self, value):
        """Validate status exists and belongs to the project."""
        from apps.projects.models import Status
        try:
            Status.objects.get(id=value)
        except Status.DoesNotExist:
            raise serializers.ValidationError('Status does not exist.')
        return value


class BulkIssueUpdateSerializer(serializers.Serializer):
    """
    Serializer for bulk updating issues.
    """
    issue_ids = serializers.ListField(
        child=serializers.IntegerField(),
        required=True
    )
    updates = serializers.DictField(
        child=serializers.CharField(),
        required=True
    )