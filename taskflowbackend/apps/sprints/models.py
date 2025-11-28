"""
Sprint models for TaskFlow.
"""

from django.db import models
from django.contrib.auth import get_user_model
from django.utils import timezone
from apps.projects.models import Project

User = get_user_model()


class Sprint(models.Model):
    """
    Sprint model for Agile sprint management.
    """
    
    class SprintStatus(models.TextChoices):
        PLANNING = 'PLANNING', 'Planning'
        ACTIVE = 'ACTIVE', 'Active'
        COMPLETED = 'COMPLETED', 'Completed'
        CLOSED = 'CLOSED', 'Closed'
    
    # Basic Information
    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name='sprints',
        help_text='Project this sprint belongs to'
    )
    name = models.CharField(
        max_length=255,
        help_text='Name of the sprint (e.g., Sprint 1, Sprint Q4 2024)'
    )
    description = models.TextField(
        blank=True,
        null=True,
        help_text='Description of sprint goals'
    )
    
    # Timeline
    start_date = models.DateField(
        null=True,
        blank=True,
        help_text='Sprint start date'
    )
    end_date = models.DateField(
        null=True,
        blank=True,
        help_text='Sprint end date'
    )
    
    # Status
    status = models.CharField(
        max_length=20,
        choices=SprintStatus.choices,
        default=SprintStatus.PLANNING,
        help_text='Current status of the sprint'
    )
    is_active = models.BooleanField(
        default=False,
        help_text='Whether this is the active sprint'
    )
    
    # Planning
    goal = models.TextField(
        blank=True,
        null=True,
        help_text='Sprint goal/objective'
    )
    planned_points = models.PositiveIntegerField(
        default=0,
        help_text='Planned story points for the sprint'
    )
    committed_points = models.PositiveIntegerField(
        default=0,
        help_text='Committed story points'
    )
    completed_points = models.PositiveIntegerField(
        default=0,
        help_text='Completed story points'
    )
    
    # Metadata
    velocity = models.PositiveIntegerField(
        default=0,
        help_text='Actual velocity (completed points)'
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        help_text='Date and time when sprint was created'
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        help_text='Date and time when sprint was last updated'
    )
    started_at = models.DateTimeField(
        null=True,
        blank=True,
        help_text='Timestamp when sprint was started'
    )
    completed_at = models.DateTimeField(
        null=True,
        blank=True,
        help_text='Timestamp when sprint was completed'
    )
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Sprint'
        verbose_name_plural = 'Sprints'
        indexes = [
            models.Index(fields=['project', 'status']),
            models.Index(fields=['project', 'is_active']),
            models.Index(fields=['-created_at']),
        ]
    
    def __str__(self):
        return f"{self.name} - {self.project.key}"
    
    def start(self):
        """Start the sprint."""
        self.status = self.SprintStatus.ACTIVE
        self.is_active = True
        self.started_at = timezone.now()
        
        # Deactivate all other sprints in the project
        Sprint.objects.filter(project=self.project, is_active=True).exclude(id=self.id).update(
            is_active=False
        )
        
        self.save()
    
    def complete(self):
        """Complete the sprint."""
        self.status = self.SprintStatus.COMPLETED
        self.is_active = False
        self.completed_at = timezone.now()
        
        # Calculate actual velocity
        from apps.issues.models import Issue
        completed_issues = Issue.objects.filter(
            sprint=self,
            is_resolved=True
        )
        self.velocity = sum(issue.story_points or 0 for issue in completed_issues)
        self.completed_points = self.velocity
        
        self.save()
    
    def close(self):
        """Close the sprint (move incomplete issues back to backlog)."""
        self.status = self.SprintStatus.CLOSED
        self.is_active = False
        self.save()
    
    @property
    def duration_days(self):
        """Get sprint duration in days."""
        if self.start_date and self.end_date:
            return (self.end_date - self.start_date).days
        return 0
    
    @property
    def remaining_days(self):
        """Get remaining days in sprint."""
        if self.end_date:
            return (self.end_date - timezone.now().date()).days
        return 0
    
    @property
    def burn_down_rate(self):
        """Get estimated burn down rate."""
        if self.duration_days > 0 and self.planned_points > 0:
            return self.planned_points / self.duration_days
        return 0
    
    @property
    def completion_percentage(self):
        """Get sprint completion percentage."""
        if self.planned_points > 0:
            return (self.completed_points / self.planned_points) * 100
        return 0


class SprintReport(models.Model):
    """
    Sprint report and metrics.
    """
    
    sprint = models.OneToOneField(
        Sprint,
        on_delete=models.CASCADE,
        related_name='report',
        help_text='Sprint this report belongs to'
    )
    
    # Metrics
    total_issues = models.PositiveIntegerField(
        default=0,
        help_text='Total issues in sprint'
    )
    completed_issues = models.PositiveIntegerField(
        default=0,
        help_text='Completed issues'
    )
    in_progress_issues = models.PositiveIntegerField(
        default=0,
        help_text='In progress issues'
    )
    blocked_issues = models.PositiveIntegerField(
        default=0,
        help_text='Blocked issues'
    )
    
    # Points
    total_points = models.PositiveIntegerField(
        default=0,
        help_text='Total story points'
    )
    completed_points = models.PositiveIntegerField(
        default=0,
        help_text='Completed story points'
    )
    remaining_points = models.PositiveIntegerField(
        default=0,
        help_text='Remaining story points'
    )
    
    # Velocity
    planned_velocity = models.PositiveIntegerField(
        default=0,
        help_text='Planned velocity'
    )
    actual_velocity = models.PositiveIntegerField(
        default=0,
        help_text='Actual velocity'
    )
    
    # Time
    total_hours = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        default=0,
        help_text='Total estimated hours'
    )
    logged_hours = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        default=0,
        help_text='Total logged hours'
    )
    
    # Quality
    defects_found = models.PositiveIntegerField(
        default=0,
        help_text='Number of defects found'
    )
    defects_fixed = models.PositiveIntegerField(
        default=0,
        help_text='Number of defects fixed'
    )
    
    # Notes
    notes = models.TextField(
        blank=True,
        null=True,
        help_text='Sprint retrospective notes'
    )
    
    created_at = models.DateTimeField(
        auto_now_add=True,
        help_text='Date and time when report was created'
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        help_text='Date and time when report was last updated'
    )
    
    class Meta:
        verbose_name = 'Sprint Report'
        verbose_name_plural = 'Sprint Reports'
    
    def __str__(self):
        return f"Report - {self.sprint.name}"