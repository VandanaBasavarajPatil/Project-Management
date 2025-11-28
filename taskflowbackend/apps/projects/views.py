"""
Views for projects app.
"""

from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404
from django.db.models import Q

from .models import Project, ProjectMember, Status
from .serializers import (
    ProjectListSerializer,
    ProjectDetailSerializer,
    ProjectCreateSerializer,
    ProjectUpdateSerializer,
    ProjectMemberSerializer,
    StatusSerializer,
)
from .permissions import IsProjectMember, IsProjectCreator
from .filters import ProjectFilter
from utils.exceptions import UserNotInProject, ProjectNotFound


class ProjectViewSet(viewsets.ModelViewSet):
    """
    ViewSet for managing projects.
    """
    permission_classes = [IsAuthenticated]
    filterset_class = ProjectFilter
    search_fields = ['name', 'key', 'description']
    ordering_fields = ['name', 'created_at', 'updated_at']
    ordering = ['-created_at']
    
    def get_queryset(self):
        """
        Filter projects by user membership.
        Only return projects the user is a member of.
        """
        user = self.request.user
        
        # If Scrum Master, can see all projects they created
        # If Employee, can only see projects they're members of
        if user.is_scrum_master:
            return Project.objects.filter(
                Q(created_by=user) | Q(members=user)
            ).distinct()
        else:
            return Project.objects.filter(members=user).distinct()
    
    def get_serializer_class(self):
        """
        Return appropriate serializer based on action.
        """
        if self.action == 'create':
            return ProjectCreateSerializer
        elif self.action == 'retrieve':
            return ProjectDetailSerializer
        elif self.action == 'update' or self.action == 'partial_update':
            return ProjectUpdateSerializer
        else:
            return ProjectListSerializer
    
    def get_permissions(self):
        """
        Return appropriate permissions based on action.
        """
        if self.action in ['create']:
            # Only Scrum Masters can create projects
            from apps.auth.permissions import IsScrumMaster
            return [IsAuthenticated(), IsScrumMaster()]
        elif self.action in ['update', 'partial_update', 'destroy']:
            return [IsAuthenticated(), IsProjectCreator()]
        else:
            return [IsAuthenticated()]
    
    def perform_create(self, serializer):
        """
        Create new project.
        """
        return serializer.save(created_by=self.request.user)
    
    @action(
        detail=True,
        methods=['GET', 'POST', 'DELETE'],
        permission_classes=[IsAuthenticated],
        url_path='members',
        url_name='project_members'
    )
    def members(self, request, pk=None):
        """
        Manage project members.
        GET: List all members
        POST: Add new member
        """
        project = self.get_object()
        
        # Verify user is in project
        if not project.members.filter(id=request.user.id).exists() and project.created_by != request.user:
            raise UserNotInProject()
        
        if request.method == 'GET':
            members = project.project_members.all()
            serializer = ProjectMemberSerializer(members, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)
        
        elif request.method == 'POST':
            # Only project admins can add members
            is_admin = project.project_members.filter(
                user=request.user,
                role=ProjectMember.MemberRole.ADMIN
            ).exists() or project.created_by == request.user
            
            if not is_admin:
                return Response(
                    {'error': 'Only project admins can add members'},
                    status=status.HTTP_403_FORBIDDEN
                )
            
            serializer = ProjectMemberSerializer(data=request.data)
            if serializer.is_valid():
                serializer.save(project=project)
                return Response(serializer.data, status=status.HTTP_201_CREATED)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    @action(
        detail=True,
        methods=['DELETE'],
        permission_classes=[IsAuthenticated],
        url_path='members/(?P<user_id>[^/.]+)',
        url_name='remove_member'
    )
    def remove_member(self, request, pk=None, user_id=None):
        """
        Remove a member from project.
        """
        project = self.get_object()
        
        # Only project admins can remove members
        is_admin = project.project_members.filter(
            user=request.user,
            role=ProjectMember.MemberRole.ADMIN
        ).exists() or project.created_by == request.user
        
        if not is_admin:
            return Response(
                {'error': 'Only project admins can remove members'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        try:
            member = ProjectMember.objects.get(project=project, user_id=user_id)
            member.delete()
            return Response(
                {'message': 'Member removed successfully'},
                status=status.HTTP_200_OK
            )
        except ProjectMember.DoesNotExist:
            return Response(
                {'error': 'Member not found'},
                status=status.HTTP_404_NOT_FOUND
            )
    
    @action(
        detail=True,
        methods=['GET'],
        permission_classes=[IsAuthenticated],
        url_path='statuses',
        url_name='project_statuses'
    )
    def statuses(self, request, pk=None):
        """
        Get all statuses for a project.
        """
        project = self.get_object()
        statuses = project.statuses.all()
        serializer = StatusSerializer(statuses, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    @action(
        detail=True,
        methods=['GET'],
        permission_classes=[IsAuthenticated],
        url_path='settings',
        url_name='project_settings'
    )
    def settings(self, request, pk=None):
        """
        Get project settings (admin only).
        """
        project = self.get_object()
        
        # Only project admins can view settings
        is_admin = project.project_members.filter(
            user=request.user,
            role=ProjectMember.MemberRole.ADMIN
        ).exists() or project.created_by == request.user
        
        if not is_admin:
            return Response(
                {'error': 'Only project admins can view settings'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        return Response({
            'project': ProjectDetailSerializer(project).data,
            'settings': {
                'allow_public': False,
                'default_assignee': None,
                'issue_types': ['Story', 'Task', 'Bug', 'Epic', 'SubTask'],
            }
        }, status=status.HTTP_200_OK)
    
    @action(
        detail=True,
        methods=['POST'],
        permission_classes=[IsAuthenticated],
        url_path='archive',
        url_name='archive_project'
    )
    def archive(self, request, pk=None):
        """
        Archive a project.
        """
        project = self.get_object()
        
        # Only creator can archive
        if project.created_by != request.user:
            return Response(
                {'error': 'Only project creator can archive'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        project.is_active = False
        project.save()
        
        return Response(
            {'message': 'Project archived successfully'},
            status=status.HTTP_200_OK
        )
    
    @action(
        detail=True,
        methods=['POST'],
        permission_classes=[IsAuthenticated],
        url_path='unarchive',
        url_name='unarchive_project'
    )
    def unarchive(self, request, pk=None):
        """
        Unarchive a project.
        """
        project = self.get_object()
        
        # Only creator can unarchive
        if project.created_by != request.user:
            return Response(
                {'error': 'Only project creator can unarchive'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        project.is_active = True
        project.save()
        
        return Response(
            {'message': 'Project unarchived successfully'},
            status=status.HTTP_200_OK
        )