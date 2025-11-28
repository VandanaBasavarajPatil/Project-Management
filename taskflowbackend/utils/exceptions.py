"""
Custom exception handlers for the TaskFlow API.
"""

from rest_framework.views import exception_handler
from rest_framework.response import Response
from rest_framework import status
import logging

logger = logging.getLogger(__name__)


def custom_exception_handler(exc, context):
    """
    Custom exception handler that formats all exceptions consistently.
    """
    response = exception_handler(exc, context)

    if response is None:
        logger.error(f"Unhandled exception: {exc}", exc_info=True)
        return Response(
            {
                'detail': 'An unexpected error occurred.',
                'error_type': type(exc).__name__,
            },
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )

    if response.status_code >= 500:
        logger.error(
            f"Server error {response.status_code}: {exc}",
            exc_info=True,
            extra={
                'request': context.get('request'),
                'view': context.get('view'),
            }
        )

    # Format the response structure
    if 'detail' in response.data:
        response.data = {
            'success': False,
            'error': str(response.data['detail']),
            'status_code': response.status_code,
        }
    else:
        response.data = {
            'success': False,
            'errors': response.data,
            'status_code': response.status_code,
        }

    return response


class TaskFlowException(Exception):
    """
    Base exception for TaskFlow application.
    """
    def __init__(self, message, status_code=status.HTTP_400_BAD_REQUEST):
        self.message = message
        self.status_code = status_code
        super().__init__(self.message)


class InvalidStatusTransition(TaskFlowException):
    """
    Raised when an invalid status transition is attempted.
    """
    def __init__(self, from_status, to_status):
        message = f"Cannot transition from '{from_status}' to '{to_status}'"
        super().__init__(message, status.HTTP_400_BAD_REQUEST)


class UserNotInProject(TaskFlowException):
    """
    Raised when a user is not a member of the project.
    """
    def __init__(self):
        message = "User is not a member of this project"
        super().__init__(message, status.HTTP_403_FORBIDDEN)


class ProjectNotFound(TaskFlowException):
    """
    Raised when a project is not found.
    """
    def __init__(self, project_id):
        message = f"Project with id {project_id} not found"
        super().__init__(message, status.HTTP_404_NOT_FOUND)


class IssueNotFound(TaskFlowException):
    """
    Raised when an issue is not found.
    """
    def __init__(self, issue_id):
        message = f"Issue with id {issue_id} not found"
        super().__init__(message, status.HTTP_404_NOT_FOUND)


class PermissionDenied(TaskFlowException):
    """
    Raised when user doesn't have permission to perform action.
    """
    def __init__(self, message="You don't have permission to perform this action"):
        super().__init__(message, status.HTTP_403_FORBIDDEN)


class InvalidInput(TaskFlowException):
    """
    Raised when input validation fails.
    """
    def __init__(self, message="Invalid input provided"):
        super().__init__(message, status.HTTP_400_BAD_REQUEST)