"""
Serializers for projects app.
"""

from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import Project, ProjectMember, Status

User = get_user_model()


class StatusSerializer(serializers.ModelSerializer):
    """
    Serializer for Status model.
    """
    
    class Meta:
        model = Status
        fields = [
            'id',
            'project',
            'name',
            'category',
            'display_order',
            'color',
            'is_default',
            'created_at',
        ]
        read_only_fields = ['id', 'created_at']


class ProjectMemberSerializer(serializers.ModelSerializer):
    """
    Serializer for ProjectMember model.
    """
    user_id = serializers.IntegerField(write_only=True)
    user_name = serializers.CharField(source='user.name', read_only=True)
    user_email = serializers.CharField(source='user.email', read_only=True)
    user_avatar = serializers.URLField(source='user.avatar_url', read_only=True)
    
    class Meta:
        model = ProjectMember
        fields = [
            'id',
            'project',
            'user_id',
            'user_name',
            'user_email',
            'user_avatar',
            'role',
            'joined_at',
        ]
        read_only_fields = ['id', 'project', 'joined_at']
    
    def validate_user_id(self, value):
        """
        Validate that user exists.
        """
        try:
            User.objects.get(id=value)
        except User.DoesNotExist:
            raise serializers.ValidationError('User does not exist.')
        return value
    
    def create(self, validated_data):
        """
        Create project member.
        """
        user_id = validated_data.pop('user_id')
        validated_data['user_id'] = user_id
        return super().create(validated_data)


class ProjectListSerializer(serializers.ModelSerializer):
    """
    Serializer for listing projects (minimal fields).
    """
    created_by_name = serializers.CharField(source='created_by.name', read_only=True)
    member_count = serializers.SerializerMethodField()
    
    class Meta:
        model = Project
        fields = [
            'id',
            'name',
            'key',
            'description',
            'created_by',
            'created_by_name',
            'is_active',
            'member_count',
            'created_at',
            'updated_at',
        ]
        read_only_fields = [
            'id',
            'created_by',
            'created_by_name',
            'created_at',
            'updated_at',
        ]
    
    def get_member_count(self, obj):
        """
        Get count of project members.
        """
        return obj.members.count()


class ProjectDetailSerializer(serializers.ModelSerializer):
    """
    Serializer for project detail view with full relationships.
    """
    created_by_name = serializers.CharField(source='created_by.name', read_only=True)
    members = ProjectMemberSerializer(source='project_members', many=True, read_only=True)
    statuses = StatusSerializer(many=True, read_only=True)
    issue_count = serializers.SerializerMethodField()
    active_sprint = serializers.SerializerMethodField()
    
    class Meta:
        model = Project
        fields = [
            'id',
            'name',
            'key',
            'description',
            'created_by',
            'created_by_name',
            'members',
            'statuses',
            'is_active',
            'issue_count',
            'active_sprint',
            'created_at',
            'updated_at',
        ]
        read_only_fields = [
            'id',
            'created_by',
            'created_by_name',
            'members',
            'statuses',
            'created_at',
            'updated_at',
        ]
    
    def get_issue_count(self, obj):
        """
        Get count of issues in project.
        """
        return obj.issues.count()
    
    def get_active_sprint(self, obj):
        """
        Get active sprint if any.
        """
        from apps.sprints.models import Sprint
        active_sprint = Sprint.objects.filter(
            project=obj,
            is_active=True
        ).first()
        
        if active_sprint:
            return {
                'id': active_sprint.id,
                'name': active_sprint.name,
                'start_date': active_sprint.start_date,
                'end_date': active_sprint.end_date,
            }
        return None


class ProjectCreateSerializer(serializers.ModelSerializer):
    """
    Serializer for creating new projects.
    """
    
    class Meta:
        model = Project
        fields = [
            'name',
            'key',
            'description',
        ]
    
    def validate_key(self, value):
        """
        Validate project key is unique and valid format.
        """
        if len(value) > 10 or len(value) < 2:
            raise serializers.ValidationError('Project key must be 2-10 characters long.')
        
        if not value.replace('_', '').isalnum():
            raise serializers.ValidationError('Project key can only contain letters, numbers, and underscores.')
        
        if Project.objects.filter(key=value.upper()).exists():
            raise serializers.ValidationError('Project key already exists.')
        
        return value
    
    def create(self, validated_data):
        """
        Create project and add creator as member.
        """
        request = self.context.get('request')
        project = Project.objects.create(
            created_by=request.user,
            **validated_data
        )
        
        # Add creator as admin member
        ProjectMember.objects.create(
            project=project,
            user=request.user,
            role=ProjectMember.MemberRole.ADMIN
        )
        
        # Create default statuses
        Status.create_default_statuses(project)
        
        return project


class ProjectUpdateSerializer(serializers.ModelSerializer):
    """
    Serializer for updating projects.
    """
    
    class Meta:
        model = Project
        fields = [
            'name',
            'description',
            'is_active',
        ]