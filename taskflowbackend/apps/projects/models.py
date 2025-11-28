"""
Project models for TaskFlow.
"""

from django.db import models
from django.contrib.auth import get_user_model
from django.utils.text import slugify

User = get_user_model()


class Project(models.Model):
    """
    Project model for TaskFlow project management.
    """
    
    # Basic Information
    name = models.CharField(
        max_length=255,
        help_text='Name of the project'
    )
    key = models.CharField(
        max_length=10,
        unique=True,
        help_text='Unique short code for project (e.g., PROJ)'
    )
    description = models.TextField(
        blank=True,
        null=True,
        help_text='Detailed description of the project'
    )
    
    # Relationships
    created_by = models.ForeignKey(
        User,
        on_delete=models.PROTECT,
        related_name='projects_created',
        help_text='Scrum Master who created the project'
    )
    members = models.ManyToManyField(
        User,
        through='ProjectMember',
        related_name='projects',
        help_text='Team members in this project'
    )
    
    # Metadata
    is_active = models.BooleanField(
        default=True,
        help_text='Whether the project is active'
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        help_text='Date and time when project was created'
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        help_text='Date and time when project was last updated'
    )
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Project'
        verbose_name_plural = 'Projects'
        indexes = [
            models.Index(fields=['key']),
            models.Index(fields=['created_by']),
            models.Index(fields=['-created_at']),
        ]
    
    def __str__(self):
        return f"{self.name} ({self.key})"
    
    def save(self, *args, **kwargs):
        """
        Override save to ensure key is uppercase.
        """
        self.key = self.key.upper()
        super().save(*args, **kwargs)


class ProjectMember(models.Model):
    """
    Through model for Project-User relationship with role information.
    """
    
    class MemberRole(models.TextChoices):
        ADMIN = 'ADMIN', 'Admin'
        DEVELOPER = 'DEVELOPER', 'Developer'
        REVIEWER = 'REVIEWER', 'Reviewer'
    
    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name='project_members',
        help_text='Project the member belongs to'
    )
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='project_memberships',
        help_text='User who is a member'
    )
    role = models.CharField(
        max_length=20,
        choices=MemberRole.choices,
        default=MemberRole.DEVELOPER,
        help_text='Role of the member in the project'
    )
    joined_at = models.DateTimeField(
        auto_now_add=True,
        help_text='Date and time when member joined project'
    )
    
    class Meta:
        unique_together = [('project', 'user')]
        ordering = ['-joined_at']
        verbose_name = 'Project Member'
        verbose_name_plural = 'Project Members'
    
    def __str__(self):
        return f"{self.user.name} - {self.project.key} ({self.role})"


class Status(models.Model):
    """
    Workflow status for issues in a project.
    """
    
    class StatusCategory(models.TextChoices):
        BACKLOG = 'BACKLOG', 'Backlog'
        TO_DO = 'TO_DO', 'To Do'
        IN_PROGRESS = 'IN_PROGRESS', 'In Progress'
        REVIEW = 'REVIEW', 'Review'
        DONE = 'DONE', 'Done'
    
    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name='statuses',
        help_text='Project this status belongs to'
    )
    name = models.CharField(
        max_length=100,
        help_text='Display name of the status'
    )
    category = models.CharField(
        max_length=20,
        choices=StatusCategory.choices,
        default=StatusCategory.TO_DO,
        help_text='Category of the status'
    )
    display_order = models.PositiveIntegerField(
        default=0,
        help_text='Order of display in board'
    )
    color = models.CharField(
        max_length=7,
        default='#0079BF',
        help_text='Hex color code for status'
    )
    is_default = models.BooleanField(
        default=False,
        help_text='Whether this is the default status for new issues'
    )
    
    created_at = models.DateTimeField(
        auto_now_add=True,
        help_text='Date and time when status was created'
    )
    
    class Meta:
        unique_together = [('project', 'name')]
        ordering = ['display_order']
        verbose_name = 'Status'
        verbose_name_plural = 'Statuses'
        indexes = [
            models.Index(fields=['project', 'display_order']),
        ]
    
    def __str__(self):
        return f"{self.name} - {self.project.key}"
    
    @staticmethod
    def create_default_statuses(project):
        """
        Create default statuses for a new project.
        """
        default_statuses = [
            ('Backlog', Status.StatusCategory.BACKLOG, 0),
            ('To Do', Status.StatusCategory.TO_DO, 1),
            ('In Progress', Status.StatusCategory.IN_PROGRESS, 2),
            ('In Review', Status.StatusCategory.REVIEW, 3),
            ('Done', Status.StatusCategory.DONE, 4),
        ]
        
        for name, category, order in default_statuses:
            Status.objects.create(
                project=project,
                name=name,
                category=category,
                display_order=order,
                is_default=(order == 0)
            )