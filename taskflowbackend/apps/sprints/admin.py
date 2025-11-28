"""
Django admin configuration for sprints app.
"""

from django.contrib import admin
from .models import Sprint, SprintReport


@admin.register(Sprint)
class SprintAdmin(admin.ModelAdmin):
    """Admin configuration for Sprint model."""
    list_display = ('name', 'project', 'status', 'is_active', 'start_date', 'end_date', 'velocity', 'created_at')
    list_filter = ('status', 'is_active', 'start_date', 'end_date', 'project')
    search_fields = ('name', 'goal', 'project__name')
    readonly_fields = ('velocity', 'created_at', 'updated_at', 'started_at', 'completed_at')
    ordering = ('-created_at',)
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('project', 'name', 'description')
        }),
        ('Timeline', {
            'fields': ('start_date', 'end_date', 'started_at', 'completed_at')
        }),
        ('Status', {
            'fields': ('status', 'is_active')
        }),
        ('Planning', {
            'fields': ('goal', 'planned_points', 'committed_points')
        }),
        ('Tracking', {
            'fields': ('completed_points', 'velocity')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(SprintReport)
class SprintReportAdmin(admin.ModelAdmin):
    """Admin configuration for SprintReport model."""
    list_display = ('sprint', 'completed_issues', 'completed_points', 'actual_velocity', 'created_at')
    list_filter = ('created_at', 'sprint__project')
    search_fields = ('sprint__name',)
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Sprint', {
            'fields': ('sprint',)
        }),
        ('Issues', {
            'fields': ('total_issues', 'completed_issues', 'in_progress_issues', 'blocked_issues')
        }),
        ('Points', {
            'fields': ('total_points', 'completed_points', 'remaining_points')
        }),
        ('Velocity', {
            'fields': ('planned_velocity', 'actual_velocity')
        }),
        ('Time', {
            'fields': ('total_hours', 'logged_hours')
        }),
        ('Quality', {
            'fields': ('defects_found', 'defects_fixed')
        }),
        ('Notes', {
            'fields': ('notes',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )