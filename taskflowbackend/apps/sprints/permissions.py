"""
Permission classes for sprints app.
"""

from rest_framework import permissions
from apps.projects.models import ProjectMember


class IsProjectMember(permissions.BasePermission):
    """
    Permission to check if user is a member of the project.
    """
    message = 'You are not a member of this project.'
    
    def has_object_permission(self, request, view, obj):
        """Check if user is a member of the sprint's project."""
        project = obj.project
        return (
            project.members.filter(id=request.user.id).exists() or
            project.created_by == request.user
        )


class CanManageSprint(permissions.BasePermission):
    """
    Permission to check if user can manage sprint.
    Only project admin can manage sprints.
    """
    message = 'Only project admins can manage sprints.'
    
    def has_object_permission(self, request, view, obj):
        """Check if user is a project admin."""
        is_admin = ProjectMember.objects.filter(
            project=obj.project,
            user=request.user,
            role=ProjectMember.MemberRole.ADMIN
        ).exists()
        
        return is_admin or obj.project.created_by == request.user