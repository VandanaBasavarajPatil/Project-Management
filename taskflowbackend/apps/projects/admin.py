"""
Django admin configuration for projects app.
"""

from django.contrib import admin
from .models import Project, ProjectMember, Status


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    """Admin configuration for Project model."""
    list_display = ('name', 'key', 'created_by', 'is_active', 'member_count', 'created_at')
    list_filter = ('is_active', 'created_at', 'updated_at')
    search_fields = ('name', 'key', 'description')
    readonly_fields = ('created_at', 'updated_at')
    ordering = ('-created_at',)
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'key', 'description')
        }),
        ('Relationships', {
            'fields': ('created_by', 'members')
        }),
        ('Status', {
            'fields': ('is_active',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    filter_horizontal = ('members',)
    
    def member_count(self, obj):
        """Display count of project members."""
        return obj.members.count()
    member_count.short_description = 'Members'


@admin.register(ProjectMember)
class ProjectMemberAdmin(admin.ModelAdmin):
    """Admin configuration for ProjectMember model."""
    list_display = ('user', 'project', 'role', 'joined_at')
    list_filter = ('role', 'joined_at', 'project')
    search_fields = ('user__name', 'user__email', 'project__name')
    readonly_fields = ('joined_at',)
    
    fieldsets = (
        ('Member Information', {
            'fields': ('project', 'user', 'role')
        }),
        ('Timestamps', {
            'fields': ('joined_at',),
            'classes': ('collapse',)
        }),
    )


@admin.register(Status)
class StatusAdmin(admin.ModelAdmin):
    """Admin configuration for Status model."""
    list_display = ('name', 'project', 'category', 'display_order', 'is_default')
    list_filter = ('category', 'is_default', 'project')
    search_fields = ('name', 'project__name')
    readonly_fields = ('created_at',)
    
    fieldsets = (
        ('Status Information', {
            'fields': ('project', 'name', 'category', 'display_order')
        }),
        ('Appearance', {
            'fields': ('color',)
        }),
        ('Settings', {
            'fields': ('is_default',)
        }),
        ('Timestamps', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        }),
    )
    
    ordering = ('project', 'display_order')