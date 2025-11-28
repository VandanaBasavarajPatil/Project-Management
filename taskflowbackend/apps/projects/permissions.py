"""
Permission classes for projects app.
"""

from rest_framework import permissions
from .models import ProjectMember


class IsProjectMember(permissions.BasePermission):
    """
    Permission to check if user is a member of the project.
    """
    message = 'You are not a member of this project.'
    
    def has_object_permission(self, request, view, obj):
        """Check if user is a member of the project."""
        return (
            obj.members.filter(id=request.user.id).exists() or
            obj.created_by == request.user
        )


class IsProjectCreator(permissions.BasePermission):
    """
    Permission to check if user is the creator of the project.
    """
    message = 'Only project creator can perform this action.'
    
    def has_object_permission(self, request, view, obj):
        """Check if user is the project creator."""
        return obj.created_by == request.user


class IsProjectAdmin(permissions.BasePermission):
    """
    Permission to check if user is an admin of the project.
    """
    message = 'Only project admins can perform this action.'
    
    def has_object_permission(self, request, view, obj):
        """Check if user is a project admin."""
        is_admin = ProjectMember.objects.filter(
            project=obj,
            user=request.user,
            role=ProjectMember.MemberRole.ADMIN
        ).exists()
        
        return is_admin or obj.created_by == request.user


class IsProjectDeveloper(permissions.BasePermission):
    """
    Permission to check if user is a developer or higher in the project.
    """
    message = 'You do not have permission to perform this action.'
    
    def has_object_permission(self, request, view, obj):
        """Check if user is a developer or admin in the project."""
        is_developer = ProjectMember.objects.filter(
            project=obj,
            user=request.user,
            role__in=[ProjectMember.MemberRole.DEVELOPER, ProjectMember.MemberRole.ADMIN]
        ).exists()
        
        return is_developer or obj.created_by == request.user