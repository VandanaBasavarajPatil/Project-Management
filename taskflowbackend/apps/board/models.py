"""
Board models for TaskFlow Kanban board.
"""

from django.db import models
from django.contrib.auth import get_user_model
from apps.projects.models import Project, Status

User = get_user_model()


class BoardConfiguration(models.Model):
    """
    Configuration for Kanban board view.
    """
    
    project = models.OneToOneField(
        Project,
        on_delete=models.CASCADE,
        related_name='board_config',
        help_text='Project this board configuration belongs to'
    )
    
    # Display Settings
    show_avatars = models.BooleanField(
        default=True,
        help_text='Show user avatars on cards'
    )
    show_story_points = models.BooleanField(
        default=True,
        help_text='Show story points on cards'
    )
    show_due_dates = models.BooleanField(
        default=True,
        help_text='Show due dates on cards'
    )
    show_labels = models.BooleanField(
        default=True,
        help_text='Show labels on cards'
    )
    
    # Board Settings
    group_by = models.CharField(
        max_length=20,
        choices=[
            ('status', 'Status'),
            ('assignee', 'Assignee'),
            ('priority', 'Priority'),
        ],
        default='status',
        help_text='Group issues by this field'
    )
    
    # Card Height
    card_height = models.CharField(
        max_length=20,
        choices=[
            ('compact', 'Compact'),
            ('normal', 'Normal'),
            ('expanded', 'Expanded'),
        ],
        default='normal',
        help_text='Card height in Kanban board'
    )
    
    # Filters
    hide_completed = models.BooleanField(
        default=False,
        help_text='Hide completed issues from board'
    )
    
    created_at = models.DateTimeField(
        auto_now_add=True,
        help_text='Date and time when configuration was created'
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        help_text='Date and time when configuration was last updated'
    )
    
    class Meta:
        verbose_name = 'Board Configuration'
        verbose_name_plural = 'Board Configurations'
    
    def __str__(self):
        return f"Board Config - {self.project.name}"


class BoardColumnOrder(models.Model):
    """
    Store custom column order for each user in a project.
    """
    
    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name='board_column_orders',
        help_text='Project this column order belongs to'
    )
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='board_column_orders',
        help_text='User this column order belongs to'
    )
    
    # Order of status IDs as JSON array
    status_order = models.JSONField(
        default=list,
        help_text='Ordered list of status IDs'
    )
    
    created_at = models.DateTimeField(
        auto_now_add=True,
        help_text='Date and time when order was created'
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        help_text='Date and time when order was last updated'
    )
    
    class Meta:
        unique_together = [('project', 'user')]
        verbose_name = 'Board Column Order'
        verbose_name_plural = 'Board Column Orders'
    
    def __str__(self):
        return f"Column Order - {self.project.key} - {self.user.name}"