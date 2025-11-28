"""
Views for issues app.
"""

from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404
from django.db.models import Q
from django_filters.rest_framework import DjangoFilterBackend

from apps.projects.models import Project
from .models import Issue, Comment, Attachment, Label, ActivityLog
from .serializers import (
    IssueListSerializer,
    IssueDetailSerializer,
    IssueCreateSerializer,
    IssueUpdateSerializer,
    IssueStatusChangeSerializer,
    CommentSerializer,
    AttachmentSerializer,
    LabelSerializer,
    ActivityLogSerializer,
    BulkIssueUpdateSerializer,
)
from .permissions import IsProjectMember, IsIssueReporter, CanEditIssue
from .filters import IssueFilter


class IssueViewSet(viewsets.ModelViewSet):
    """
    ViewSet for managing issues/tasks.
    """
    permission_classes = [IsAuthenticated]
    filterset_class = IssueFilter
    search_fields = ['title', 'description', 'key']
    ordering_fields = ['priority', 'due_date', 'created_at', 'updated_at']
    ordering = ['-created_at']
    
    def get_project(self):
        """Get project from URL parameters."""
        project_id = self.kwargs.get('project_id')
        return get_object_or_404(Project, id=project_id)
    
    def get_queryset(self):
        """
        Filter issues by project.
        Only return issues from projects the user is a member of.
        """
        project = self.get_project()
        
        # Check if user is project member
        if not (project.members.filter(id=self.request.user.id).exists() or 
                project.created_by == self.request.user):
            return Issue.objects.none()
        
        return Issue.objects.filter(project=project).select_related(
            'project', 'status', 'reporter', 'assignee', 'sprint'
        ).prefetch_related('labels', 'comments', 'attachments')
    
    def get_serializer_class(self):
        """Return appropriate serializer based on action."""
        if self.action == 'create':
            return IssueCreateSerializer
        elif self.action == 'retrieve':
            return IssueDetailSerializer
        elif self.action == 'update' or self.action == 'partial_update':
            return IssueUpdateSerializer
        elif self.action == 'list':
            return IssueListSerializer
        else:
            return IssueDetailSerializer
    
    def get_serializer_context(self):
        """Add project_id to serializer context."""
        context = super().get_serializer_context()
        context['project_id'] = self.kwargs.get('project_id')
        return context
    
    def get_permissions(self):
        """Return appropriate permissions based on action."""
        if self.action in ['create']:
            return [IsAuthenticated(), IsProjectMember()]
        elif self.action in ['update', 'partial_update', 'destroy']:
            return [IsAuthenticated(), CanEditIssue()]
        elif self.action == 'comments':
            return [IsAuthenticated(), IsProjectMember()]
        else:
            return [IsAuthenticated()]
    
    def perform_create(self, serializer):
        """Create new issue and log activity."""
        issue = serializer.save()
        
        # Log activity
        ActivityLog.objects.create(
            issue=issue,
            user=self.request.user,
            action_type=ActivityLog.ActionType.CREATED,
            description=f"Issue created: {issue.title}"
        )
    
    def perform_update(self, serializer):
        """Update issue and log changes."""
        original_issue = self.get_object()
        updated_issue = serializer.save()
        
        # Log changes for each field
        for field, value in serializer.validated_data.items():
            old_value = getattr(original_issue, field)
            if old_value != value:
                action_type = self._get_action_type(field)
                ActivityLog.objects.create(
                    issue=updated_issue,
                    user=self.request.user,
                    action_type=action_type,
                    from_value=str(old_value),
                    to_value=str(value)
                )
    
    @staticmethod
    def _get_action_type(field):
        """Map field name to action type."""
        field_to_action = {
            'status': ActivityLog.ActionType.STATUS_CHANGED,
            'assignee': ActivityLog.ActionType.ASSIGNED,
            'priority': ActivityLog.ActionType.PRIORITY_CHANGED,
            'title': ActivityLog.ActionType.TITLE_EDITED,
            'description': ActivityLog.ActionType.DESCRIPTION_EDITED,
            'sprint': ActivityLog.ActionType.SPRINT_CHANGED,
        }
        return field_to_action.get(field, ActivityLog.ActionType.CREATED)
    
    @action(
        detail=True,
        methods=['PATCH'],
        permission_classes=[IsAuthenticated],
        url_path='change-status',
        url_name='change_status'
    )
    def change_status(self, request, project_id=None, pk=None):
        """
        Change issue status.
        """
        issue = self.get_object()
        
        serializer = IssueStatusChangeSerializer(data=request.data)
        if serializer.is_valid():
            old_status = issue.status
            issue.status_id = serializer.validated_data['status_id']
            issue.save()
            
            # Log activity
            ActivityLog.objects.create(
                issue=issue,
                user=request.user,
                action_type=ActivityLog.ActionType.STATUS_CHANGED,
                from_value=str(old_status),
                to_value=str(issue.status)
            )
            
            return Response(
                IssueDetailSerializer(issue).data,
                status=status.HTTP_200_OK
            )
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    @action(
        detail=True,
        methods=['GET', 'POST'],
        permission_classes=[IsAuthenticated],
        url_path='comments',
        url_name='issue_comments'
    )
    def comments(self, request, project_id=None, pk=None):
        """
        Manage issue comments.
        GET: List comments
        POST: Add new comment
        """
        issue = self.get_object()
        
        if request.method == 'GET':
            comments = issue.comments.all()
            serializer = CommentSerializer(comments, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)
        
        elif request.method == 'POST':
            serializer = CommentSerializer(data=request.data)
            if serializer.is_valid():
                comment = Comment.objects.create(
                    issue=issue,
                    author=request.user,
                    content=request.data.get('content')
                )
                
                # Log activity
                ActivityLog.objects.create(
                    issue=issue,
                    user=request.user,
                    action_type=ActivityLog.ActionType.COMMENT_ADDED,
                    description=f"Comment added: {comment.id}"
                )
                
                return Response(
                    CommentSerializer(comment).data,
                    status=status.HTTP_201_CREATED
                )
            
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    @action(
        detail=True,
        methods=['DELETE'],
        permission_classes=[IsAuthenticated],
        url_path='comments/(?P<comment_id>[^/.]+)',
        url_name='delete_comment'
    )
    def delete_comment(self, request, project_id=None, pk=None, comment_id=None):
        """Delete a comment."""
        issue = self.get_object()
        
        try:
            comment = Comment.objects.get(id=comment_id, issue=issue)
            
            # Only comment author or project admin can delete
            if comment.author != request.user:
                return Response(
                    {'error': 'Only comment author can delete'},
                    status=status.HTTP_403_FORBIDDEN
                )
            
            comment.delete()
            return Response(
                {'message': 'Comment deleted successfully'},
                status=status.HTTP_200_OK
            )
        except Comment.DoesNotExist:
            return Response(
                {'error': 'Comment not found'},
                status=status.HTTP_404_NOT_FOUND
            )
    
    @action(
        detail=True,
        methods=['GET', 'POST'],
        permission_classes=[IsAuthenticated],
        url_path='attachments',
        url_name='issue_attachments'
    )
    def attachments(self, request, project_id=None, pk=None):
        """
        Manage issue attachments.
        GET: List attachments
        POST: Upload new attachment
        """
        issue = self.get_object()
        
        if request.method == 'GET':
            attachments = issue.attachments.all()
            serializer = AttachmentSerializer(attachments, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)
        
        elif request.method == 'POST':
            file = request.FILES.get('file')
            if not file:
                return Response(
                    {'error': 'File is required'},
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            attachment = Attachment.objects.create(
                issue=issue,
                file=file,
                original_filename=file.name,
                file_size=file.size,
                file_type=file.content_type,
                uploaded_by=request.user
            )
            
            # Log activity
            ActivityLog.objects.create(
                issue=issue,
                user=request.user,
                action_type=ActivityLog.ActionType.ATTACHMENT_ADDED,
                description=f"Attachment added: {file.name}"
            )
            
            return Response(
                AttachmentSerializer(attachment).data,
                status=status.HTTP_201_CREATED
            )
    
    @action(
        detail=True,
        methods=['DELETE'],
        permission_classes=[IsAuthenticated],
        url_path='attachments/(?P<attachment_id>[^/.]+)',
        url_name='delete_attachment'
    )
    def delete_attachment(self, request, project_id=None, pk=None, attachment_id=None):
        """Delete an attachment."""
        issue = self.get_object()
        
        try:
            attachment = Attachment.objects.get(id=attachment_id, issue=issue)
            
            # Only uploader or project admin can delete
            if attachment.uploaded_by != request.user:
                return Response(
                    {'error': 'Only uploader can delete'},
                    status=status.HTTP_403_FORBIDDEN
                )
            
            attachment.delete()
            return Response(
                {'message': 'Attachment deleted successfully'},
                status=status.HTTP_200_OK
            )
        except Attachment.DoesNotExist:
            return Response(
                {'error': 'Attachment not found'},
                status=status.HTTP_404_NOT_FOUND
            )
    
    @action(
        detail=True,
        methods=['GET'],
        permission_classes=[IsAuthenticated],
        url_path='activity',
        url_name='issue_activity'
    )
    def activity(self, request, project_id=None, pk=None):
        """Get activity log for an issue."""
        issue = self.get_object()
        logs = issue.activity_logs.all()
        serializer = ActivityLogSerializer(logs, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    @action(
        detail=True,
        methods=['POST'],
        permission_classes=[IsAuthenticated],
        url_path='assign',
        url_name='assign_issue'
    )
    def assign(self, request, project_id=None, pk=None):
        """Assign issue to a user."""
        issue = self.get_object()
        assignee_id = request.data.get('assignee_id')
        
        if not assignee_id:
            return Response(
                {'error': 'assignee_id is required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        old_assignee = issue.assignee
        issue.assignee_id = assignee_id
        issue.save()
        
        # Log activity
        ActivityLog.objects.create(
            issue=issue,
            user=request.user,
            action_type=ActivityLog.ActionType.ASSIGNED,
            from_value=str(old_assignee) if old_assignee else 'Unassigned',
            to_value=str(issue.assignee) if issue.assignee else 'Unassigned'
        )
        
        return Response(
            IssueDetailSerializer(issue).data,
            status=status.HTTP_200_OK
        )
    
    @action(
        detail=True,
        methods=['POST'],
        permission_classes=[IsAuthenticated],
        url_path='resolve',
        url_name='resolve_issue'
    )
    def resolve(self, request, project_id=None, pk=None):
        """Mark issue as resolved."""
        issue = self.get_object()
        issue.mark_resolved()
        
        # Log activity
        ActivityLog.objects.create(
            issue=issue,
            user=request.user,
            action_type=ActivityLog.ActionType.RESOLVED,
            description='Issue marked as resolved'
        )
        
        return Response(
            IssueDetailSerializer(issue).data,
            status=status.HTTP_200_OK
        )
    
    @action(
        detail=True,
        methods=['POST'],
        permission_classes=[IsAuthenticated],
        url_path='reopen',
        url_name='reopen_issue'
    )
    def reopen(self, request, project_id=None, pk=None):
        """Reopen a resolved issue."""
        issue = self.get_object()
        issue.mark_unresolved()
        
        # Log activity
        ActivityLog.objects.create(
            issue=issue,
            user=request.user,
            action_type=ActivityLog.ActionType.REOPENED,
            description='Issue reopened'
        )
        
        return Response(
            IssueDetailSerializer(issue).data,
            status=status.HTTP_200_OK
        )