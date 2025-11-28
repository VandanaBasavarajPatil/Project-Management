"""
Views for sprints app.
"""

from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404
from django.db.models import Q

from apps.projects.models import Project
from apps.issues.models import Issue
from .models import Sprint, SprintReport
from .serializers import (
    SprintListSerializer,
    SprintDetailSerializer,
    SprintCreateSerializer,
    SprintUpdateSerializer,
    SprintActionSerializer,
    SprintReportSerializer,
    AddIssuesToSprintSerializer,
    RemoveIssuesFromSprintSerializer,
)
from .permissions import IsProjectMember, CanManageSprint
from .filters import SprintFilter


class SprintViewSet(viewsets.ModelViewSet):
    """
    ViewSet for managing sprints.
    """
    permission_classes = [IsAuthenticated]
    filterset_class = SprintFilter
    search_fields = ['name', 'goal']
    ordering_fields = ['start_date', 'end_date', 'created_at']
    ordering = ['-created_at']
    
    def get_project(self):
        """Get project from URL parameters."""
        project_id = self.kwargs.get('project_id')
        return get_object_or_404(Project, id=project_id)
    
    def get_queryset(self):
        """
        Filter sprints by project.
        Only return sprints from projects the user is a member of.
        """
        project = self.get_project()
        
        # Check if user is project member
        if not (project.members.filter(id=self.request.user.id).exists() or 
                project.created_by == self.request.user):
            return Sprint.objects.none()
        
        return Sprint.objects.filter(project=project).prefetch_related('issues', 'report')
    
    def get_serializer_class(self):
        """Return appropriate serializer based on action."""
        if self.action == 'create':
            return SprintCreateSerializer
        elif self.action == 'retrieve':
            return SprintDetailSerializer
        elif self.action == 'update' or self.action == 'partial_update':
            return SprintUpdateSerializer
        elif self.action == 'list':
            return SprintListSerializer
        else:
            return SprintDetailSerializer
    
    def get_serializer_context(self):
        """Add project_id to serializer context."""
        context = super().get_serializer_context()
        context['project_id'] = self.kwargs.get('project_id')
        return context
    
    def get_permissions(self):
        """Return appropriate permissions based on action."""
        if self.action in ['create', 'update', 'partial_update', 'destroy', 'start', 'complete', 'close']:
            return [IsAuthenticated(), CanManageSprint()]
        else:
            return [IsAuthenticated()]
    
    def perform_create(self, serializer):
        """Create new sprint."""
        project = self.get_project()
        return serializer.save(project=project)
    
    @action(
        detail=True,
        methods=['POST'],
        permission_classes=[IsAuthenticated],
        url_path='start',
        url_name='start_sprint'
    )
    def start(self, request, project_id=None, pk=None):
        """
        Start a sprint.
        """
        sprint = self.get_object()
        
        # Check if user can manage sprint
        from apps.projects.models import ProjectMember
        is_admin = ProjectMember.objects.filter(
            project=sprint.project,
            user=request.user,
            role=ProjectMember.MemberRole.ADMIN
        ).exists() or sprint.project.created_by == request.user
        
        if not is_admin:
            return Response(
                {'error': 'Only project admins can start sprints'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        sprint.start()
        return Response(
            SprintDetailSerializer(sprint).data,
            status=status.HTTP_200_OK
        )
    
    @action(
        detail=True,
        methods=['POST'],
        permission_classes=[IsAuthenticated],
        url_path='complete',
        url_name='complete_sprint'
    )
    def complete(self, request, project_id=None, pk=None):
        """
        Complete a sprint.
        """
        sprint = self.get_object()
        
        # Check if user can manage sprint
        from apps.projects.models import ProjectMember
        is_admin = ProjectMember.objects.filter(
            project=sprint.project,
            user=request.user,
            role=ProjectMember.MemberRole.ADMIN
        ).exists() or sprint.project.created_by == request.user
        
        if not is_admin:
            return Response(
                {'error': 'Only project admins can complete sprints'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        sprint.complete()
        
        # Create or update sprint report
        report, created = SprintReport.objects.get_or_create(sprint=sprint)
        
        return Response(
            SprintDetailSerializer(sprint).data,
            status=status.HTTP_200_OK
        )
    
    @action(
        detail=True,
        methods=['POST'],
        permission_classes=[IsAuthenticated],
        url_path='close',
        url_name='close_sprint'
    )
    def close(self, request, project_id=None, pk=None):
        """
        Close a sprint.
        """
        sprint = self.get_object()
        
        # Check if user can manage sprint
        from apps.projects.models import ProjectMember
        is_admin = ProjectMember.objects.filter(
            project=sprint.project,
            user=request.user,
            role=ProjectMember.MemberRole.ADMIN
        ).exists() or sprint.project.created_by == request.user
        
        if not is_admin:
            return Response(
                {'error': 'Only project admins can close sprints'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        sprint.close()
        return Response(
            SprintDetailSerializer(sprint).data,
            status=status.HTTP_200_OK
        )
    
    @action(
        detail=True,
        methods=['GET'],
        permission_classes=[IsAuthenticated],
        url_path='report',
        url_name='sprint_report'
    )
    def report(self, request, project_id=None, pk=None):
        """
        Get sprint report.
        """
        sprint = self.get_object()
        
        try:
            report = sprint.report
            serializer = SprintReportSerializer(report)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except SprintReport.DoesNotExist:
            return Response(
                {'error': 'Sprint report not found'},
                status=status.HTTP_404_NOT_FOUND
            )
    
    @action(
        detail=True,
        methods=['POST'],
        permission_classes=[IsAuthenticated],
        url_path='add-issues',
        url_name='add_issues_to_sprint'
    )
    def add_issues(self, request, project_id=None, pk=None):
        """
        Add issues to sprint.
        """
        sprint = self.get_object()
        
        serializer = AddIssuesToSprintSerializer(data=request.data)
        if serializer.is_valid():
            issue_ids = serializer.validated_data['issue_ids']
            issues = Issue.objects.filter(id__in=issue_ids, project=sprint.project)
            
            updated_count = issues.update(sprint=sprint)
            
            return Response({
                'message': f'{updated_count} issues added to sprint',
                'updated_count': updated_count
            }, status=status.HTTP_200_OK)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    @action(
        detail=True,
        methods=['POST'],
        permission_classes=[IsAuthenticated],
        url_path='remove-issues',
        url_name='remove_issues_from_sprint'
    )
    def remove_issues(self, request, project_id=None, pk=None):
        """
        Remove issues from sprint.
        """
        sprint = self.get_object()
        
        serializer = RemoveIssuesFromSprintSerializer(data=request.data)
        if serializer.is_valid():
            issue_ids = serializer.validated_data['issue_ids']
            issues = Issue.objects.filter(id__in=issue_ids, sprint=sprint)
            
            updated_count = issues.update(sprint=None)
            
            return Response({
                'message': f'{updated_count} issues removed from sprint',
                'updated_count': updated_count
            }, status=status.HTTP_200_OK)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    @action(
        detail=True,
        methods=['GET'],
        permission_classes=[IsAuthenticated],
        url_path='burndown',
        url_name='sprint_burndown'
    )
    def burndown(self, request, project_id=None, pk=None):
        """
        Get sprint burndown data for chart.
        """
        sprint = self.get_object()
        
        # Get issues in sprint
        issues = sprint.issues.all()
        
        burndown_data = {
            'sprint_name': sprint.name,
            'total_points': sprint.planned_points,
            'completed_points': sprint.completed_points,
            'remaining_points': sprint.planned_points - sprint.completed_points,
            'burn_rate': sprint.burn_down_rate,
            'completion_percentage': sprint.completion_percentage,
            'issues': {
                'total': issues.count(),
                'completed': issues.filter(is_resolved=True).count(),
                'in_progress': issues.filter(status__category='IN_PROGRESS').count(),
                'blocked': 0,  # Can be extended
            },
            'dates': {
                'start_date': sprint.start_date,
                'end_date': sprint.end_date,
                'remaining_days': sprint.remaining_days,
            }
        }
        
        return Response(burndown_data, status=status.HTTP_200_OK)
    
    @action(
        detail=False,
        methods=['GET'],
        permission_classes=[IsAuthenticated],
        url_path='active',
        url_name='active_sprint'
    )
    def active_sprint(self, request, project_id=None):
        """
        Get the active sprint for the project.
        """
        project = self.get_project()
        
        try:
            sprint = Sprint.objects.get(project=project, is_active=True)
            serializer = SprintDetailSerializer(sprint)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Sprint.DoesNotExist:
            return Response(
                {'error': 'No active sprint found'},
                status=status.HTTP_404_NOT_FOUND
            )