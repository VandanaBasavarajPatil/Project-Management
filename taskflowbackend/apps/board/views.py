"""
Views for board app - Kanban board management.
"""

from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404
from django.db.models import Count, Sum, Q

from apps.projects.models import Project, Status
from apps.issues.models import Issue, ActivityLog
from .models import BoardConfiguration, BoardColumnOrder
from .serializers import (
    BoardConfigurationSerializer,
    BoardColumnOrderSerializer,
    BoardViewSerializer,
    IssueMoveSerializer,
    BulkIssuesMoveSerializer,
)
from .permissions import IsProjectMember


class BoardViewSet(viewsets.ViewSet):
    """
    ViewSet for Kanban board operations.
    """
    permission_classes = [IsAuthenticated]
    
    def get_project(self):
        """Get project from URL parameters."""
        project_id = self.kwargs.get('project_id')
        return get_object_or_404(Project, id=project_id)
    
    @action(
        detail=False,
        methods=['GET'],
        permission_classes=[IsAuthenticated],
        url_path='view',
        url_name='board_view'
    )
    def view(self, request, project_id=None):
        """
        Get complete Kanban board view.
        """
        project = self.get_project()
        
        # Check if user is project member
        if not (project.members.filter(id=request.user.id).exists() or 
                project.created_by == request.user):
            return Response(
                {'error': 'You are not a member of this project'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        # Get or create board configuration
        board_config, created = BoardConfiguration.objects.get_or_create(
            project=project,
            defaults={'group_by': 'status'}
        )
        
        # Get all statuses for the project
        statuses = Status.objects.filter(project=project).order_by('display_order')
        
        # Build board columns
        columns = []
        total_issues = 0
        total_points = 0
        completed_issues = 0
        completed_points = 0
        
        for status_obj in statuses:
            issues = Issue.objects.filter(
                project=project,
                status=status_obj
            ).select_related('assignee', 'reporter')
            
            if board_config.hide_completed:
                issues = issues.filter(is_resolved=False)
            
            from apps.issues.serializers import IssueListSerializer
            
            issue_count = issues.count()
            total_points_in_column = sum(issue.story_points or 0 for issue in issues)
            
            columns.append({
                'id': status_obj.id,
                'name': status_obj.name,
                'color': status_obj.color,
                'category': status_obj.category,
                'display_order': status_obj.display_order,
                'issue_count': issue_count,
                'total_points': total_points_in_column,
                'issues': IssueListSerializer(issues, many=True).data,
            })
            
            total_issues += issue_count
            total_points += total_points_in_column
            
            if status_obj.category == 'DONE':
                completed_issues += issue_count
                completed_points += total_points_in_column
        
        board_data = {
            'project_id': project.id,
            'project_key': project.key,
            'group_by': board_config.group_by,
            'columns': columns,
            'configuration': BoardConfigurationSerializer(board_config).data,
            'total_issues': total_issues,
            'total_points': total_points,
            'completed_issues': completed_issues,
            'completed_points': completed_points,
        }
        
        return Response(board_data, status=status.HTTP_200_OK)
    
    @action(
        detail=False,
        methods=['POST'],
        permission_classes=[IsAuthenticated],
        url_path='move-issue',
        url_name='move_issue'
    )
    def move_issue(self, request, project_id=None):
        """
        Move an issue between statuses (drag-drop).
        """
        project = self.get_project()
        
        serializer = IssueMoveSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
        try:
            issue = Issue.objects.get(
                id=serializer.validated_data['issue_id'],
                project=project
            )
        except Issue.DoesNotExist:
            return Response(
                {'error': 'Issue not found'},
                status=status.HTTP_404_NOT_FOUND
            )
        
        old_status = issue.status
        new_status_id = serializer.validated_data['to_status_id']
        
        try:
            new_status = Status.objects.get(id=new_status_id, project=project)
        except Status.DoesNotExist:
            return Response(
                {'error': 'Target status not found'},
                status=status.HTTP_404_NOT_FOUND
            )
        
        issue.status = new_status
        issue.save()
        
        # Log activity
        ActivityLog.objects.create(
            issue=issue,
            user=request.user,
            action_type=ActivityLog.ActionType.STATUS_CHANGED,
            from_value=str(old_status),
            to_value=str(new_status),
            description=f'Status changed via board drag-drop'
        )
        
        from apps.issues.serializers import IssueDetailSerializer
        return Response(
            IssueDetailSerializer(issue).data,
            status=status.HTTP_200_OK
        )
    
    @action(
        detail=False,
        methods=['POST'],
        permission_classes=[IsAuthenticated],
        url_path='bulk-move',
        url_name='bulk_move'
    )
    def bulk_move(self, request, project_id=None):
        """
        Bulk move multiple issues to a new status.
        """
        project = self.get_project()
        
        serializer = BulkIssuesMoveSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
        issue_ids = serializer.validated_data['issue_ids']
        new_status_id = serializer.validated_data['to_status_id']
        
        try:
            new_status = Status.objects.get(id=new_status_id, project=project)
        except Status.DoesNotExist:
            return Response(
                {'error': 'Target status not found'},
                status=status.HTTP_404_NOT_FOUND
            )
        
        issues = Issue.objects.filter(id__in=issue_ids, project=project)
        updated_count = 0
        
        for issue in issues:
            old_status = issue.status
            issue.status = new_status
            issue.save()
            
            # Log activity
            ActivityLog.objects.create(
                issue=issue,
                user=request.user,
                action_type=ActivityLog.ActionType.STATUS_CHANGED,
                from_value=str(old_status),
                to_value=str(new_status),
                description='Status changed via bulk move'
            )
            updated_count += 1
        
        return Response({
            'message': f'{updated_count} issues moved successfully',
            'updated_count': updated_count,
        }, status=status.HTTP_200_OK)
    
    @action(
        detail=False,
        methods=['GET', 'PUT'],
        permission_classes=[IsAuthenticated],
        url_path='config',
        url_name='board_config'
    )
    def config(self, request, project_id=None):
        """
        Get or update board configuration.
        """
        project = self.get_project()
        
        # Check if user is project admin
        from apps.projects.models import ProjectMember
        is_admin = ProjectMember.objects.filter(
            project=project,
            user=request.user,
            role=ProjectMember.MemberRole.ADMIN
        ).exists() or project.created_by == request.user
        
        board_config, created = BoardConfiguration.objects.get_or_create(
            project=project
        )
        
        if request.method == 'GET':
            serializer = BoardConfigurationSerializer(board_config)
            return Response(serializer.data, status=status.HTTP_200_OK)
        
        elif request.method == 'PUT':
            if not is_admin:
                return Response(
                    {'error': 'Only project admins can update board configuration'},
                    status=status.HTTP_403_FORBIDDEN
                )
            
            serializer = BoardConfigurationSerializer(board_config, data=request.data, partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    @action(
        detail=False,
        methods=['GET', 'POST'],
        permission_classes=[IsAuthenticated],
        url_path='column-order',
        url_name='column_order'
    )
    def column_order(self, request, project_id=None):
        """
        Get or save custom column order for user.
        """
        project = self.get_project()
        
        if request.method == 'GET':
            try:
                column_order = BoardColumnOrder.objects.get(
                    project=project,
                    user=request.user
                )
                serializer = BoardColumnOrderSerializer(column_order)
                return Response(serializer.data, status=status.HTTP_200_OK)
            except BoardColumnOrder.DoesNotExist:
                return Response(
                    {'status_order': []},
                    status=status.HTTP_200_OK
                )
        
        elif request.method == 'POST':
            column_order, created = BoardColumnOrder.objects.get_or_create(
                project=project,
                user=request.user
            )
            
            serializer = BoardColumnOrderSerializer(column_order, data=request.data, partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)