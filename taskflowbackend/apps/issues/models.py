"""
Issue/Task models for TaskFlow.
"""

from django.db import models
from django.contrib.auth import get_user_model
from django.utils import timezone
from apps.projects.models import Project, Status

User = get_user_model()


class Label(models.Model):
    """
    Label/Tag model for categorizing issues.
    """
    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name='labels',
        help_text='Project this label belongs to'
    )
    name = models.CharField(
        max_length=50,
        help_text='Name of the label'
    )
    color = models.CharField(
        max_length=7,
        default='#0079BF',
        help_text='Hex color code for label'
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        help_text='Date and time when label was created'
    )
    
    class Meta:
        unique_together = [('project', 'name')]
        ordering = ['name']
        verbose_name = 'Label'
        verbose_name_plural = 'Labels'
    
    def __str__(self):
        return f"{self.name} - {self.project.key}"


class Issue(models.Model):
    """
    Issue/Task model for TaskFlow project management.
    """
    
    class IssueType(models.TextChoices):
        STORY = 'STORY', 'Story'
        TASK = 'TASK', 'Task'
        BUG = 'BUG', 'Bug'
        EPIC = 'EPIC', 'Epic'
        SUBTASK = 'SUBTASK', 'Sub-task'
    
    class Priority(models.TextChoices):
        LOW = 'LOW', 'Low'
        MEDIUM = 'MEDIUM', 'Medium'
        HIGH = 'HIGH', 'High'
        CRITICAL = 'CRITICAL', 'Critical'
    
    # Identification
    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name='issues',
        help_text='Project this issue belongs to'
    )
    key = models.CharField(
        max_length=20,
        unique=True,
        help_text='Unique issue key (e.g., PROJ-1)'
    )
    sequence_number = models.PositiveIntegerField(
        help_text='Sequential number for issue in project'
    )
    
    # Content
    title = models.CharField(
        max_length=255,
        help_text='Title of the issue'
    )
    description = models.TextField(
        blank=True,
        null=True,
        help_text='Detailed description of the issue (rich text)'
    )
    
    # Classification
    issue_type = models.CharField(
        max_length=20,
        choices=IssueType.choices,
        default=IssueType.TASK,
        help_text='Type of issue'
    )
    priority = models.CharField(
        max_length=20,
        choices=Priority.choices,
        default=Priority.MEDIUM,
        help_text='Priority level of the issue'
    )
    status = models.ForeignKey(
        Status,
        on_delete=models.SET_NULL,
        null=True,
        related_name='issues',
        help_text='Current status of the issue'
    )
    labels = models.ManyToManyField(
        Label,
        blank=True,
        related_name='issues',
        help_text='Labels associated with issue'
    )
    
    # Assignment and Tracking
    reporter = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        related_name='issues_reported',
        help_text='User who created the issue'
    )
    assignee = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='issues_assigned',
        help_text='User assigned to work on the issue'
    )
    
    # Estimation and Planning
    story_points = models.PositiveIntegerField(
        null=True,
        blank=True,
        help_text='Story points for the issue'
    )
    estimated_hours = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        null=True,
        blank=True,
        help_text='Estimated hours to complete'
    )
    actual_hours = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        null=True,
        blank=True,
        help_text='Actual hours spent'
    )
    
    # Dates
    start_date = models.DateField(
        null=True,
        blank=True,
        help_text='Planned start date'
    )
    due_date = models.DateField(
        null=True,
        blank=True,
        help_text='Due date for the issue'
    )
    
    # Sprint and Parent
    sprint = models.ForeignKey(
        'sprints.Sprint',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='issues',
        help_text='Sprint this issue belongs to'
    )
    parent_issue = models.ForeignKey(
        'self',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='subtasks',
        help_text='Parent issue if this is a subtask'
    )
    
    # Metadata
    is_resolved = models.BooleanField(
        default=False,
        help_text='Whether the issue is resolved'
    )
    resolution_date = models.DateTimeField(
        null=True,
        blank=True,
        help_text='Date and time when issue was resolved'
    )
    
    created_at = models.DateTimeField(
        auto_now_add=True,
        help_text='Date and time when issue was created'
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        help_text='Date and time when issue was last updated'
    )
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Issue'
        verbose_name_plural = 'Issues'
        indexes = [
            models.Index(fields=['project', 'sequence_number']),
            models.Index(fields=['assignee']),
            models.Index(fields=['status']),
            models.Index(fields=['sprint']),
            models.Index(fields=['-created_at']),
        ]
    
    def __str__(self):
        return f"{self.key} - {self.title}"
    
    def save(self, *args, **kwargs):
        """
        Override save to:
        1. Generate sequence number if creating new issue
        2. Generate issue key
        """
        if not self.pk:
            # Get next sequence number
            last_issue = Issue.objects.filter(project=self.project).order_by('-sequence_number').first()
            self.sequence_number = (last_issue.sequence_number + 1) if last_issue else 1
            self.key = f"{self.project.key}-{self.sequence_number}"
        
        super().save(*args, **kwargs)
    
    def mark_resolved(self):
        """Mark issue as resolved."""
        self.is_resolved = True
        self.resolution_date = timezone.now()
        self.save()
    
    def mark_unresolved(self):
        """Mark issue as unresolved."""
        self.is_resolved = False
        self.resolution_date = None
        self.save()


class Comment(models.Model):
    """
    Comment model for issue discussions.
    """
    issue = models.ForeignKey(
        Issue,
        on_delete=models.CASCADE,
        related_name='comments',
        help_text='Issue this comment belongs to'
    )
    author = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        related_name='comments',
        help_text='User who wrote the comment'
    )
    content = models.TextField(
        help_text='Content of the comment (supports markdown)'
    )
    is_edited = models.BooleanField(
        default=False,
        help_text='Whether the comment has been edited'
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        help_text='Date and time when comment was created'
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        help_text='Date and time when comment was last updated'
    )
    
    class Meta:
        ordering = ['created_at']
        verbose_name = 'Comment'
        verbose_name_plural = 'Comments'
        indexes = [
            models.Index(fields=['issue', 'created_at']),
        ]
    
    def __str__(self):
        return f"Comment by {self.author.name} on {self.issue.key}"


class Attachment(models.Model):
    """
    Attachment model for uploading files to issues.
    """
    issue = models.ForeignKey(
        Issue,
        on_delete=models.CASCADE,
        related_name='attachments',
        help_text='Issue this attachment belongs to'
    )
    file = models.FileField(
        upload_to='issue_attachments/%Y/%m/%d/',
        help_text='Uploaded file'
    )
    original_filename = models.CharField(
        max_length=255,
        help_text='Original name of the file'
    )
    file_size = models.BigIntegerField(
        help_text='Size of the file in bytes'
    )
    file_type = models.CharField(
        max_length=50,
        help_text='MIME type of the file'
    )
    uploaded_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        related_name='attachments_uploaded',
        help_text='User who uploaded the file'
    )
    uploaded_at = models.DateTimeField(
        auto_now_add=True,
        help_text='Date and time when file was uploaded'
    )
    
    class Meta:
        ordering = ['-uploaded_at']
        verbose_name = 'Attachment'
        verbose_name_plural = 'Attachments'
        indexes = [
            models.Index(fields=['issue']),
        ]
    
    def __str__(self):
        return f"{self.original_filename} - {self.issue.key}"


class ActivityLog(models.Model):
    """
    Activity log for tracking all changes to an issue.
    """
    
    class ActionType(models.TextChoices):
        CREATED = 'CREATED', 'Issue Created'
        STATUS_CHANGED = 'STATUS_CHANGED', 'Status Changed'
        ASSIGNED = 'ASSIGNED', 'Assigned'
        DESCRIPTION_EDITED = 'DESCRIPTION_EDITED', 'Description Edited'
        TITLE_EDITED = 'TITLE_EDITED', 'Title Edited'
        PRIORITY_CHANGED = 'PRIORITY_CHANGED', 'Priority Changed'
        LABEL_ADDED = 'LABEL_ADDED', 'Label Added'
        LABEL_REMOVED = 'LABEL_REMOVED', 'Label Removed'
        COMMENT_ADDED = 'COMMENT_ADDED', 'Comment Added'
        ATTACHMENT_ADDED = 'ATTACHMENT_ADDED', 'Attachment Added'
        SPRINT_CHANGED = 'SPRINT_CHANGED', 'Sprint Changed'
        RESOLVED = 'RESOLVED', 'Issue Resolved'
        REOPENED = 'REOPENED', 'Issue Reopened'
    
    issue = models.ForeignKey(
        Issue,
        on_delete=models.CASCADE,
        related_name='activity_logs',
        help_text='Issue this activity belongs to'
    )
    user = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        related_name='activity_logs',
        help_text='User who performed the action'
    )
    action_type = models.CharField(
        max_length=30,
        choices=ActionType.choices,
        help_text='Type of action performed'
    )
    from_value = models.CharField(
        max_length=500,
        blank=True,
        null=True,
        help_text='Previous value'
    )
    to_value = models.CharField(
        max_length=500,
        blank=True,
        null=True,
        help_text='New value'
    )
    description = models.TextField(
        blank=True,
        null=True,
        help_text='Additional description of the change'
    )
    timestamp = models.DateTimeField(
        auto_now_add=True,
        help_text='Date and time when action was performed'
    )
    
    class Meta:
        ordering = ['-timestamp']
        verbose_name = 'Activity Log'
        verbose_name_plural = 'Activity Logs'
        indexes = [
            models.Index(fields=['issue', '-timestamp']),
            models.Index(fields=['user', '-timestamp']),
            models.Index(fields=['action_type']),
        ]
    
    def __str__(self):
        return f"{self.action_type} on {self.issue.key} by {self.user.name if self.user else 'Unknown'}"