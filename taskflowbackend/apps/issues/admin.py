"""
Django admin configuration for issues app.
"""

from django.contrib import admin
from .models import Issue, Comment, Attachment, Label, ActivityLog


@admin.register(Issue)
class IssueAdmin(admin.ModelAdmin):
    """Admin configuration for Issue model."""
    list_display = ('key', 'title', 'priority', 'status', 'assignee', 'project', 'created_at')
    list_filter = ('priority', 'status', 'issue_type', 'is_resolved', 'created_at', 'project')
    search_fields = ('key', 'title', 'description')
    readonly_fields = ('key', 'sequence_number', 'created_at', 'updated_at', 'resolution_date')
    ordering = ('-created_at',)
    
    fieldsets = (
        ('Identification', {
            'fields': ('project', 'key', 'sequence_number')
        }),
        ('Content', {
            'fields': ('title', 'description')
        }),
        ('Classification', {
            'fields': ('issue_type', 'priority', 'status', 'labels')
        }),
        ('Assignment', {
            'fields': ('reporter', 'assignee')
        }),
        ('Planning', {
            'fields': ('story_points', 'estimated_hours', 'actual_hours', 'sprint', 'parent_issue')
        }),
        ('Dates', {
            'fields': ('start_date', 'due_date')
        }),
        ('Resolution', {
            'fields': ('is_resolved', 'resolution_date')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    filter_horizontal = ('labels',)


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    """Admin configuration for Comment model."""
    list_display = ('id', 'issue', 'author', 'created_at')
    list_filter = ('created_at', 'is_edited')
    search_fields = ('issue__key', 'author__name', 'content')
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Comment', {
            'fields': ('issue', 'author', 'content')
        }),
        ('Status', {
            'fields': ('is_edited',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(Attachment)
class AttachmentAdmin(admin.ModelAdmin):
    """Admin configuration for Attachment model."""
    list_display = ('original_filename', 'issue', 'file_type', 'file_size', 'uploaded_by', 'uploaded_at')
    list_filter = ('file_type', 'uploaded_at')
    search_fields = ('original_filename', 'issue__key', 'uploaded_by__name')
    readonly_fields = ('uploaded_at', 'file_size', 'file_type')
    
    fieldsets = (
        ('File', {
            'fields': ('issue', 'file', 'original_filename', 'file_type', 'file_size')
        }),
        ('Upload Info', {
            'fields': ('uploaded_by', 'uploaded_at')
        }),
    )


@admin.register(Label)
class LabelAdmin(admin.ModelAdmin):
    """Admin configuration for Label model."""
    list_display = ('name', 'project', 'color', 'created_at')
    list_filter = ('project', 'created_at')
    search_fields = ('name', 'project__name')
    readonly_fields = ('created_at',)
    
    fieldsets = (
        ('Label', {
            'fields': ('project', 'name', 'color')
        }),
        ('Timestamps', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        }),
    )


@admin.register(ActivityLog)
class ActivityLogAdmin(admin.ModelAdmin):
    """Admin configuration for ActivityLog model."""
    list_display = ('issue', 'action_type', 'user', 'timestamp')
    list_filter = ('action_type', 'timestamp')
    search_fields = ('issue__key', 'user__name')
    readonly_fields = ('timestamp',)
    
    fieldsets = (
        ('Activity', {
            'fields': ('issue', 'user', 'action_type')
        }),
        ('Changes', {
            'fields': ('from_value', 'to_value', 'description')
        }),
        ('Timestamps', {
            'fields': ('timestamp',),
            'classes': ('collapse',)
        }),
    )