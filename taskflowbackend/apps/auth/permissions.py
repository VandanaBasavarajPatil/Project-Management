"""
Permission classes for auth app.
"""

from rest_framework import permissions
from django.contrib.auth import get_user_model

User = get_user_model()


class IsScrumMaster(permissions.BasePermission):
    """
    Permission to check if user is a Scrum Master.
    """
    message = 'Only Scrum Masters can perform this action.'
    
    def has_permission(self, request, view):
        """Check if user is authenticated and is a Scrum Master."""
        return (
            request.user and
            request.user.is_authenticated and
            request.user.is_scrum_master
        )


class IsScrumMasterOrReadOnly(permissions.BasePermission):
    """
    Permission to allow read-only access to all users,
    but write access only to Scrum Masters.
    """
    
    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        
        return (
            request.user and
            request.user.is_authenticated and
            request.user.is_scrum_master
        )


class IsEmployee(permissions.BasePermission):
    """
    Permission to check if user is an Employee.
    """
    message = 'Only Employees can perform this action.'
    
    def has_permission(self, request, view):
        """Check if user is authenticated and is an Employee."""
        return (
            request.user and
            request.user.is_authenticated and
            request.user.is_employee
        )


class IsOwnerOrReadOnly(permissions.BasePermission):
    """
    Permission to allow users to edit their own profile
    or read-only access for others.
    """
    
    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        
        return obj == request.user


class IsOwner(permissions.BasePermission):
    """
    Permission to allow users to edit their own objects only.
    """
    
    def has_object_permission(self, request, view, obj):
        return obj == request.user