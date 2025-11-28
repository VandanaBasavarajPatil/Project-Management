"""
Permission classes for issues app.
"""

from rest_framework import permissions
from apps.projects.models import ProjectMember


class IsProjectMember(permissions.BasePermission):
    """
    Permission to check if user is a member of the project.
    """
    message = 'You are not a member of this project.'
    
    def has_object_permission(self, request, view, obj):
        """Check if user is a member of the issue's project."""
        project = obj.project if hasattr(obj, 'project') else obj
        return (
            project.members.filter(id=request.user.id).exists() or
            project.created_by == request.user
        )


class IsIssueReporter(permissions.BasePermission):
    """
    Permission to check if user is the reporter of the issue.
    """
    message = 'Only issue reporter can perform this action.'
    
    def has_object_permission(self, request, view, obj):
        """Check if user is the issue reporter."""
        return obj.reporter == request.user


class CanEditIssue(permissions.BasePermission):
    """
    Permission to check if user can edit the issue.
    Only reporter or project admin can edit.
    """
    message = 'You do not have permission to edit this issue.'
    
    def has_object_permission(self, request, view, obj):
        """
        Check if user can edit the issue.
        """
        # Reporter can always edit
        if obj.reporter == request.user:
            return True
        
        # Project admin can edit
        is_admin = ProjectMember.objects.filter(
            project=obj.project,
            user=request.user,
            role=ProjectMember.MemberRole.ADMIN
        ).exists()
        
        # Project creator can edit
        return is_admin or obj.project.created_by == request.user


class CanAddComment(permissions.BasePermission):
    """
    Permission to check if user can add comments to issue.
    """
    message = 'You do not have permission to comment on this issue.'
    
    def has_object_permission(self, request, view, obj):
        """
        Check if user is a project member to add comment.
        """
        return (
            obj.project.members.filter(id=request.user.id).exists() or
            obj.project.created_by == request.user
        )


class CanDeleteComment(permissions.BasePermission):
    """
    Permission to check if user can delete a comment.
    """
    message = 'You can only delete your own comments.'
    
    def has_object_permission(self, request, view, obj):
        """
        Check if user is comment author or project admin.
        """
        # Comment author can delete
        if obj.author == request.user:
            return True
        
        # Project admin can delete
        is_admin = ProjectMember.objects.filter(
            project=obj.issue.project,
            user=request.user,
            role=ProjectMember.MemberRole.ADMIN
        ).exists()
        
        return is_admin or obj.issue.project.created_by == request.user