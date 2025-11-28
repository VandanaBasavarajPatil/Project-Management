"""
Django admin configuration for board app.
"""

from django.contrib import admin
from .models import BoardConfiguration, BoardColumnOrder


@admin.register(BoardConfiguration)
class BoardConfigurationAdmin(admin.ModelAdmin):
    """Admin configuration for BoardConfiguration model."""
    list_display = ('project', 'group_by', 'card_height', 'hide_completed', 'created_at')
    list_filter = ('group_by', 'card_height', 'hide_completed', 'created_at')
    search_fields = ('project__name',)
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Project', {
            'fields': ('project',)
        }),
        ('Display Settings', {
            'fields': ('show_avatars', 'show_story_points', 'show_due_dates', 'show_labels')
        }),
        ('Board Settings', {
            'fields': ('group_by', 'card_height', 'hide_completed')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(BoardColumnOrder)
class BoardColumnOrderAdmin(admin.ModelAdmin):
    """Admin configuration for BoardColumnOrder model."""
    list_display = ('project', 'user', 'created_at')
    list_filter = ('project', 'created_at')
    search_fields = ('project__name', 'user__name')
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Order', {
            'fields': ('project', 'user', 'status_order')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )