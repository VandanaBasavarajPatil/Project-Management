"""
Analytics models for TaskFlow behavioral tracking and insights.
"""

from django.db import models
from django.contrib.auth import get_user_model
from apps.projects.models import Project
from apps.issues.models import Issue

User = get_user_model()


class BehavioralEvent(models.Model):
    """
    Tracks user behavioral events for analytics and insights.
    """
    
    class EventType(models.TextChoices):
        ISSUE_CREATED = 'ISSUE_CREATED', 'Issue Created'
        ISSUE_UPDATED = 'ISSUE_UPDATED', 'Issue Updated'
        ISSUE_CLOSED = 'ISSUE_CLOSED', 'Issue Closed'
        COMMENT_ADDED = 'COMMENT_ADDED', 'Comment Added'
        ISSUE_ASSIGNED = 'ISSUE_ASSIGNED', 'Issue Assigned'
        STATUS_CHANGED = 'STATUS_CHANGED', 'Status Changed'
        SPRINT_STARTED = 'SPRINT_STARTED', 'Sprint Started'
        SPRINT_COMPLETED = 'SPRINT_COMPLETED', 'Sprint Completed'
        ISSUE_VIEWED = 'ISSUE_VIEWED', 'Issue Viewed'
        BOARD_VIEWED = 'BOARD_VIEWED', 'Board Viewed'
        REPORT_GENERATED = 'REPORT_GENERATED', 'Report Generated'
    
    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name='behavioral_events',
        help_text='Project where event occurred'
    )
    user = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        related_name='behavioral_events',
        help_text='User who performed the event'
    )
    issue = models.ForeignKey(
        Issue,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='behavioral_events',
        help_text='Related issue (if applicable)'
    )
    
    event_type = models.CharField(
        max_length=30,
        choices=EventType.choices,
        help_text='Type of event'
    )
    
    # Event metadata
    metadata = models.JSONField(
        default=dict,
        help_text='Additional event data'
    )
    duration_seconds = models.PositiveIntegerField(
        null=True,
        blank=True,
        help_text='Duration of activity in seconds'
    )
    
    timestamp = models.DateTimeField(
        auto_now_add=True,
        help_text='When the event occurred'
    )
    
    class Meta:
        ordering = ['-timestamp']
        verbose_name = 'Behavioral Event'
        verbose_name_plural = 'Behavioral Events'
        indexes = [
            models.Index(fields=['project', '-timestamp']),
            models.Index(fields=['user', '-timestamp']),
            models.Index(fields=['event_type']),
        ]
    
    def __str__(self):
        return f"{self.event_type} - {self.user.name if self.user else 'Unknown'}"


class UserProductivityMetrics(models.Model):
    """
    Daily productivity metrics for users.
    """
    
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='productivity_metrics',
        help_text='User these metrics belong to'
    )
    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name='productivity_metrics',
        help_text='Project these metrics are for'
    )
    date = models.DateField(
        help_text='Date of metrics'
    )
    
    # Activity metrics
    issues_created = models.PositiveIntegerField(
        default=0,
        help_text='Number of issues created'
    )
    issues_closed = models.PositiveIntegerField(
        default=0,
        help_text='Number of issues closed'
    )
    issues_updated = models.PositiveIntegerField(
        default=0,
        help_text='Number of issues updated'
    )
    comments_added = models.PositiveIntegerField(
        default=0,
        help_text='Number of comments added'
    )
    
    # Time metrics
    active_time_minutes = models.PositiveIntegerField(
        default=0,
        help_text='Active time in minutes'
    )
    
    created_at = models.DateTimeField(
        auto_now_add=True,
        help_text='When metrics were recorded'
    )
    
    class Meta:
        unique_together = [('user', 'project', 'date')]
        ordering = ['-date']
        verbose_name = 'User Productivity Metrics'
        verbose_name_plural = 'User Productivity Metrics'
    
    def __str__(self):
        return f"{self.user.name} - {self.date}"


class ProjectAnalytics(models.Model):
    """
    Project-level analytics and metrics.
    """
    
    project = models.OneToOneField(
        Project,
        on_delete=models.CASCADE,
        related_name='analytics',
        help_text='Project these analytics belong to'
    )
    
    # Issue metrics
    total_issues = models.PositiveIntegerField(
        default=0,
        help_text='Total issues created'
    )
    closed_issues = models.PositiveIntegerField(
        default=0,
        help_text='Total issues closed'
    )
    average_resolution_time = models.PositiveIntegerField(
        default=0,
        help_text='Average resolution time in hours'
    )
    
    # Team metrics
    total_members = models.PositiveIntegerField(
        default=0,
        help_text='Total team members'
    )
    active_members = models.PositiveIntegerField(
        default=0,
        help_text='Active members this month'
    )
    
    # Velocity metrics
    average_velocity = models.PositiveIntegerField(
        default=0,
        help_text='Average sprint velocity'
    )
    
    # Quality metrics
    defect_rate = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        default=0,
        help_text='Percentage of bugs vs total issues'
    )
    
    updated_at = models.DateTimeField(
        auto_now=True,
        help_text='When analytics were last updated'
    )
    
    class Meta:
        verbose_name = 'Project Analytics'
        verbose_name_plural = 'Project Analytics'
    
    def __str__(self):
        return f"Analytics - {self.project.name}"


class Suggestion(models.Model):
    """
    AI-generated suggestions based on analytics.
    """
    
    class SuggestionType(models.TextChoices):
        PRODUCTIVITY = 'PRODUCTIVITY', 'Productivity Insight'
        RISK = 'RISK', 'Risk Alert'
        OPPORTUNITY = 'OPPORTUNITY', 'Opportunity'
        BOTTLENECK = 'BOTTLENECK', 'Bottleneck Detected'
        PERFORMANCE = 'PERFORMANCE', 'Performance Insight'
    
    class Priority(models.TextChoices):
        LOW = 'LOW', 'Low'
        MEDIUM = 'MEDIUM', 'Medium'
        HIGH = 'HIGH', 'High'
        CRITICAL = 'CRITICAL', 'Critical'
    
    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name='suggestions',
        help_text='Project this suggestion is for'
    )
    user = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='suggestions',
        help_text='User this suggestion is for (if applicable)'
    )
    
    suggestion_type = models.CharField(
        max_length=20,
        choices=SuggestionType.choices,
        help_text='Type of suggestion'
    )
    priority = models.CharField(
        max_length=20,
        choices=Priority.choices,
        default=Priority.MEDIUM,
        help_text='Priority level'
    )
    
    title = models.CharField(
        max_length=255,
        help_text='Suggestion title'
    )
    description = models.TextField(
        help_text='Detailed suggestion'
    )
    
    # Action
    recommended_action = models.TextField(
        blank=True,
        null=True,
        help_text='Recommended action to take'
    )
    
    # Tracking
    is_read = models.BooleanField(
        default=False,
        help_text='Whether user has read this suggestion'
    )
    is_actioned = models.BooleanField(
        default=False,
        help_text='Whether suggested action was taken'
    )
    
    created_at = models.DateTimeField(
        auto_now_add=True,
        help_text='When suggestion was created'
    )
    read_at = models.DateTimeField(
        null=True,
        blank=True,
        help_text='When suggestion was read'
    )
    actioned_at = models.DateTimeField(
        null=True,
        blank=True,
        help_text='When suggestion was actioned'
    )
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Suggestion'
        verbose_name_plural = 'Suggestions'
        indexes = [
            models.Index(fields=['project', '-created_at']),
            models.Index(fields=['user', '-created_at']),
            models.Index(fields=['is_read']),
        ]
    
    def __str__(self):
        return f"{self.title} - {self.project.key}"