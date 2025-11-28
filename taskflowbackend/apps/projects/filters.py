"""
Filters for projects app.
"""

import django_filters
from .models import Project


class ProjectFilter(django_filters.FilterSet):
    """
    Filter set for Project model.
    """
    name = django_filters.CharFilter(
        field_name='name',
        lookup_expr='icontains',
        help_text='Filter by project name (partial match)'
    )
    key = django_filters.CharFilter(
        field_name='key',
        lookup_expr='iexact',
        help_text='Filter by project key'
    )
    is_active = django_filters.BooleanFilter(
        field_name='is_active',
        help_text='Filter by active status'
    )
    created_by = django_filters.NumberFilter(
        field_name='created_by__id',
        help_text='Filter by creator user ID'
    )
    created_after = django_filters.DateTimeFilter(
        field_name='created_at',
        lookup_expr='gte',
        help_text='Filter by creation date (from)'
    )
    created_before = django_filters.DateTimeFilter(
        field_name='created_at',
        lookup_expr='lte',
        help_text='Filter by creation date (until)'
    )
    
    class Meta:
        model = Project
        fields = []