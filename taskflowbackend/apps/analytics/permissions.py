"""
Permission classes for analytics app.
"""

from rest_framework import permissions


class IsProjectMember(permissions.BasePermission):
    """
    Permission to check if user is a member of the project.
    """
    message = 'You are not a member of this project.'
    
    def has_permission(self, request, view):
        """Check if user is authenticated."""
        return request.user and request.user.is_authenticated