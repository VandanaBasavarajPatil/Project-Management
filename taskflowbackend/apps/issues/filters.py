"""
Filters for issues app.
"""

import django_filters
from .models import Issue


class IssueFilter(django_filters.FilterSet):
    """
    Filter set for Issue model.
    """
    title = django_filters.CharFilter(
        field_name='title',
        lookup_expr='icontains',
        help_text='Filter by issue title (partial match)'
    )
    key = django_filters.CharFilter(
        field_name='key',
        lookup_expr='iexact',
        help_text='Filter by issue key'
    )
    issue_type = django_filters.MultipleChoiceFilter(
        field_name='issue_type',
        choices=Issue.IssueType.choices,
        help_text='Filter by issue type'
    )
    priority = django_filters.MultipleChoiceFilter(
        field_name='priority',
        choices=Issue.Priority.choices,
        help_text='Filter by priority'
    )
    status = django_filters.NumberFilter(
        field_name='status__id',
        help_text='Filter by status ID'
    )
    assignee = django_filters.NumberFilter(
        field_name='assignee__id',
        help_text='Filter by assignee user ID'
    )
    reporter = django_filters.NumberFilter(
        field_name='reporter__id',
        help_text='Filter by reporter user ID'
    )
    sprint = django_filters.NumberFilter(
        field_name='sprint__id',
        help_text='Filter by sprint ID'
    )
    is_resolved = django_filters.BooleanFilter(
        field_name='is_resolved',
        help_text='Filter by resolution status'
    )
    due_date_from = django_filters.DateFilter(
        field_name='due_date',
        lookup_expr='gte',
        help_text='Filter by due date from'
    )
    due_date_to = django_filters.DateFilter(
        field_name='due_date',
        lookup_expr='lte',
        help_text='Filter by due date until'
    )
    created_after = django_filters.DateTimeFilter(
        field_name='created_at',
        lookup_expr='gte',
        help_text='Filter by creation date from'
    )
    created_before = django_filters.DateTimeFilter(
        field_name='created_at',
        lookup_expr='lte',
        help_text='Filter by creation date until'
    )
    
    class Meta:
        model = Issue
        fields = []