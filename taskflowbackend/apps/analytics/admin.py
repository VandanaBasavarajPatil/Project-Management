
"""
Django admin configuration for analytics app.
"""

from django.contrib import admin
from .models import (
    BehavioralEvent,
    UserProductivityMetrics,
    ProjectAnalytics,
    Suggestion,
)


@admin.register(BehavioralEvent)
class BehavioralEventAdmin(admin.ModelAdmin):
    """Admin configuration for BehavioralEvent model."""
    list_display = ('event_type', 'user', 'project', 'timestamp')
    list_filter = ('event_type', 'timestamp', 'project')
    search_fields = ('user__name', 'project__name')
    readonly_fields = ('timestamp',)
    
    fieldsets = (
        ('Event', {
            'fields': ('event_type', 'project', 'user', 'issue')
        }),
        ('Details', {
            'fields': ('metadata', 'duration_seconds')
        }),
        ('Timestamp', {
            'fields': ('timestamp',),
            'classes': ('collapse',)
        }),
    )


@admin.register(UserProductivityMetrics)
class UserProductivityMetricsAdmin(admin.ModelAdmin):
    """Admin configuration for UserProductivityMetrics model."""
    list_display = ('user', 'project', 'date', 'issues_created', 'issues_closed', 'active_time_minutes')
    list_filter = ('project', 'date', 'user')
    search_fields = ('user__name', 'project__name')
    readonly_fields = ('created_at',)
    
    fieldsets = (
        ('User & Project', {
            'fields': ('user', 'project', 'date')
        }),
        ('Issues', {
            'fields': ('issues_created', 'issues_closed', 'issues_updated')
        }),
        ('Activity', {
            'fields': ('comments_added', 'active_time_minutes')
        }),
        ('Timestamps', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        }),
    )


@admin.register(ProjectAnalytics)
class ProjectAnalyticsAdmin(admin.ModelAdmin):
    """Admin configuration for ProjectAnalytics model."""
    list_display = ('project', 'total_issues', 'closed_issues', 'average_velocity', 'defect_rate')
    list_filter = ('updated_at',)
    search_fields = ('project__name',)
    readonly_fields = ('updated_at',)
    
    fieldsets = (
        ('Project', {
            'fields': ('project',)
        }),
        ('Issues', {
            'fields': ('total_issues', 'closed_issues', 'average_resolution_time')
        }),
        ('Team', {
            'fields': ('total_members', 'active_members')
        }),
        ('Performance', {
            'fields': ('average_velocity', 'defect_rate')
        }),
        ('Timestamps', {
            'fields': ('updated_at',),
            'classes': ('collapse',)
        }),
    )


@admin.register(Suggestion)
class SuggestionAdmin(admin.ModelAdmin):
    """Admin configuration for Suggestion model."""
    list_display = ('title', 'project', 'suggestion_type', 'priority', 'is_read', 'is_actioned', 'created_at')
    list_filter = ('suggestion_type', 'priority', 'is_read', 'is_actioned', 'created_at')
    search_fields = ('title', 'description', 'project__name')
    readonly_fields = ('created_at', 'read_at', 'actioned_at')
    
    fieldsets = (
        ('Suggestion', {
            'fields': ('project', 'user', 'title', 'suggestion_type', 'priority')
        }),
        ('Content', {
            'fields': ('description', 'recommended_action')
        }),
        ('Status', {
            'fields': ('is_read', 'read_at', 'is_actioned', 'actioned_at')
        }),
        ('Timestamps', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        }),
    )