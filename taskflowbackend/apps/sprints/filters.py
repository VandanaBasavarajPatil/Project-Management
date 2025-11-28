"""
Filters for sprints app.
"""

import django_filters
from .models import Sprint


class SprintFilter(django_filters.FilterSet):
    """
    Filter set for Sprint model.
    """
    name = django_filters.CharFilter(
        field_name='name',
        lookup_expr='icontains',
        help_text='Filter by sprint name (partial match)'
    )
    status = django_filters.ChoiceFilter(
        field_name='status',
        choices=Sprint.SprintStatus.choices,
        help_text='Filter by sprint status'
    )
    is_active = django_filters.BooleanFilter(
        field_name='is_active',
        help_text='Filter by active status'
    )
    start_date_from = django_filters.DateFilter(
        field_name='start_date',
        lookup_expr='gte',
        help_text='Filter by start date from'
    )
    start_date_to = django_filters.DateFilter(
        field_name='start_date',
        lookup_expr='lte',
        help_text='Filter by start date until'
    )
    end_date_from = django_filters.DateFilter(
        field_name='end_date',
        lookup_expr='gte',
        help_text='Filter by end date from'
    )
    end_date_to = django_filters.DateFilter(
        field_name='end_date',
        lookup_expr='lte',
        help_text='Filter by end date until'
    )
    
    class Meta:
        model = Sprint
        fields = []