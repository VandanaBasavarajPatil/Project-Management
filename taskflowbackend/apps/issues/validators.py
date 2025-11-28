"""
Validators for issues app.
"""

from django.core.exceptions import ValidationError
from .models import Issue, Status


def validate_issue_status_transition(from_status, to_status):
    """
    Validate that status transition is allowed.
    
    Args:
        from_status: Current status
        to_status: New status
        
    Raises:
        ValidationError: If transition is not allowed
    """
    # Define allowed transitions
    # For now, allow all transitions
    # In future, can implement strict workflow rules
    
    if to_status is None:
        raise ValidationError("Target status cannot be null.")
    
    return True


def validate_issue_priority(priority):
    """
    Validate issue priority is valid.
    """
    valid_priorities = [choice[0] for choice in Issue.Priority.choices]
    if priority not in valid_priorities:
        raise ValidationError(f"Invalid priority: {priority}")
    return True


def validate_issue_type(issue_type):
    """
    Validate issue type is valid.
    """
    valid_types = [choice[0] for choice in Issue.IssueType.choices]
    if issue_type not in valid_types:
        raise ValidationError(f"Invalid issue type: {issue_type}")
    return True


def validate_story_points(story_points):
    """
    Validate story points are reasonable.
    """
    if story_points is not None:
        if story_points < 0:
            raise ValidationError("Story points cannot be negative.")
        if story_points > 100:
            raise ValidationError("Story points seem unreasonably high.")
    return True


def validate_estimated_hours(estimated_hours):
    """
    Validate estimated hours are reasonable.
    """
    if estimated_hours is not None:
        if estimated_hours < 0:
            raise ValidationError("Estimated hours cannot be negative.")
        if estimated_hours > 1000:
            raise ValidationError("Estimated hours seem unreasonably high.")
    return True