"""
Views for analytics app.
"""

from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404
from django.db.models import Count, Sum, Q, Avg
from django.utils import timezone
from datetime import timedelta
from datetime import datetime
import pandas as pd

from apps.projects.models import Project
from apps.issues.models import Issue
from .models import (
    BehavioralEvent,
    UserProductivityMetrics,
    ProjectAnalytics,
    Suggestion,
)
from .serializers import (
    BehavioralEventSerializer,
    UserProductivityMetricsSerializer,
    ProjectAnalyticsSerializer,
    SuggestionSerializer,
    DashboardMetricsSerializer,
)


class AnalyticsViewSet(viewsets.ViewSet):
    """
    ViewSet for analytics operations.
    """
    permission_classes = [IsAuthenticated]
    
    def get_project(self):
        """Get project from URL parameters."""
        project_id = self.kwargs.get('project_id')
        return get_object_or_404(Project, id=project_id)
    
    @action(
        detail=False,
        methods=['GET'],
        permission_classes=[IsAuthenticated],
        url_path='project',
        url_name='project_analytics'
    )
    def project_analytics(self, request, project_id=None):
        """
        Get project-level analytics.
        """
        project = self.get_project()
        
        # Check if user is project member
        if not (project.members.filter(id=request.user.id).exists() or 
                project.created_by == request.user):
            return Response(
                {'error': 'You are not a member of this project'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        # Get or create analytics
        analytics, created = ProjectAnalytics.objects.get_or_create(project=project)
        
        # Calculate metrics
        total_issues = Issue.objects.filter(project=project).count()
        closed_issues = Issue.objects.filter(project=project, is_resolved=True).count()
        
        # Average resolution time
        resolved_issues = Issue.objects.filter(
            project=project,
            is_resolved=True,
            resolution_date__isnull=False
        )
        
        resolution_times = []
        for issue in resolved_issues:
            if issue.created_at and issue.resolution_date:
                delta = (issue.resolution_date - issue.created_at).total_seconds() / 3600
                resolution_times.append(delta)
        
        avg_resolution_time = int(sum(resolution_times) / len(resolution_times)) if resolution_times else 0
        
        # Update analytics
        analytics.total_issues = total_issues
        analytics.closed_issues = closed_issues
        analytics.average_resolution_time = avg_resolution_time
        analytics.total_members = project.members.count() + 1  # +1 for creator
        analytics.save()
        
        serializer = ProjectAnalyticsSerializer(analytics)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    @action(
        detail=False,
        methods=['GET'],
        permission_classes=[IsAuthenticated],
        url_path='user/(?P<user_id>\d+)',
        url_name='user_productivity'
    )
    def user_productivity(self, request, project_id=None, user_id=None):
        """
        Get user productivity metrics.
        """
        project = self.get_project()
        
        # Get user
        from django.contrib.auth import get_user_model
        User = get_user_model()
        
        try:
            user = User.objects.get(id=user_id)
        except User.DoesNotExist:
            return Response(
                {'error': 'User not found'},
                status=status.HTTP_404_NOT_FOUND
            )
        
        # Get date range from query params
        days = int(request.query_params.get('days', 30))
        start_date = timezone.now().date() - timedelta(days=days)
        
        # Get metrics
        metrics = UserProductivityMetrics.objects.filter(
            user=user,
            project=project,
            date__gte=start_date
        ).order_by('-date')
        
        # Aggregate
        total_created = sum(m.issues_created for m in metrics)
        total_closed = sum(m.issues_closed for m in metrics)
        total_comments = sum(m.comments_added for m in metrics)
        total_active_minutes = sum(m.active_time_minutes for m in metrics)
        
        serializer = UserProductivityMetricsSerializer(metrics, many=True)
        
        return Response({
            'user': {
                'id': user.id,
                'name': user.name,
                'email': user.email
            },
            'date_range': {
                'start': start_date,
                'end': timezone.now().date(),
                'days': days
            },
            'aggregate': {
                'total_created': total_created,
                'total_closed': total_closed,
                'total_comments': total_comments,
                'total_active_minutes': total_active_minutes,
                'average_issues_per_day': round(total_created / days, 2) if days > 0 else 0,
            },
            'daily_metrics': serializer.data
        }, status=status.HTTP_200_OK)
    
    @action(
        detail=False,
        methods=['GET'],
        permission_classes=[IsAuthenticated],
        url_path='events',
        url_name='behavioral_events'
    )
    def behavioral_events(self, request, project_id=None):
        """
        Get behavioral events for project.
        """
        project = self.get_project()
        
        # Check if user is project member
        if not (project.members.filter(id=request.user.id).exists() or 
                project.created_by == request.user):
            return Response(
                {'error': 'You are not a member of this project'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        # Get events
        events = BehavioralEvent.objects.filter(project=project).order_by('-timestamp')
        
        # Filter by type if provided
        event_type = request.query_params.get('type')
        if event_type:
            events = events.filter(event_type=event_type)
        
        # Filter by user if provided
        user_id = request.query_params.get('user_id')
        if user_id:
            events = events.filter(user_id=user_id)
        
        # Pagination
        limit = int(request.query_params.get('limit', 50))
        offset = int(request.query_params.get('offset', 0))
        
        total = events.count()
        events = events[offset:offset+limit]
        
        serializer = BehavioralEventSerializer(events, many=True)
        
        return Response({
            'count': total,
            'limit': limit,
            'offset': offset,
            'results': serializer.data
        }, status=status.HTTP_200_OK)
    
    @action(
        detail=False,
        methods=['GET'],
        permission_classes=[IsAuthenticated],
        url_path='suggestions',
        url_name='suggestions'
    )
    def suggestions(self, request, project_id=None):
        """
        Get AI-generated suggestions for project.
        """
        project = self.get_project()
        
        # Check if user is project member
        if not (project.members.filter(id=request.user.id).exists() or 
                project.created_by == request.user):
            return Response(
                {'error': 'You are not a member of this project'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        # Get suggestions
        suggestions = Suggestion.objects.filter(project=project).order_by('-created_at')
        
        # Filter by priority if provided
        priority = request.query_params.get('priority')
        if priority:
            suggestions = suggestions.filter(priority=priority)
        
        # Filter by read status if provided
        is_read = request.query_params.get('is_read')
        if is_read is not None:
            is_read = is_read.lower() == 'true'
            suggestions = suggestions.filter(is_read=is_read)
        
        # Pagination
        limit = int(request.query_params.get('limit', 20))
        offset = int(request.query_params.get('offset', 0))
        
        total = suggestions.count()
        suggestions = suggestions[offset:offset+limit]
        
        serializer = SuggestionSerializer(suggestions, many=True)
        
        return Response({
            'count': total,
            'limit': limit,
            'offset': offset,
            'results': serializer.data
        }, status=status.HTTP_200_OK)
    
    @action(
        detail=True,
        methods=['POST'],
        permission_classes=[IsAuthenticated],
        url_path='suggestions/(?P<suggestion_id>\d+)/read',
        url_name='mark_suggestion_read'
    )
    def mark_suggestion_read(self, request, project_id=None, suggestion_id=None):
        """
        Mark suggestion as read.
        """
        try:
            suggestion = Suggestion.objects.get(id=suggestion_id)
        except Suggestion.DoesNotExist:
            return Response(
                {'error': 'Suggestion not found'},
                status=status.HTTP_404_NOT_FOUND
            )
        
        suggestion.is_read = True
        suggestion.read_at = timezone.now()
        suggestion.save()
        
        serializer = SuggestionSerializer(suggestion)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    @action(
        detail=True,
        methods=['POST'],
        permission_classes=[IsAuthenticated],
        url_path='suggestions/(?P<suggestion_id>\d+)/action',
        url_name='mark_suggestion_actioned'
    )
    def mark_suggestion_actioned(self, request, project_id=None, suggestion_id=None):
        """
        Mark suggestion as actioned.
        """
        try:
            suggestion = Suggestion.objects.get(id=suggestion_id)
        except Suggestion.DoesNotExist:
            return Response(
                {'error': 'Suggestion not found'},
                status=status.HTTP_404_NOT_FOUND
            )
        
        suggestion.is_actioned = True
        suggestion.actioned_at = timezone.now()
        suggestion.save()
        
        serializer = SuggestionSerializer(suggestion)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    @action(
        detail=False,
        methods=['GET'],
        permission_classes=[IsAuthenticated],
        url_path='dashboard',
        url_name='dashboard_metrics'
    )
    def dashboard_metrics(self, request, project_id=None):
        """
        Get comprehensive dashboard metrics.
        """
        project = self.get_project()
        
        # Check if user is project member
        if not (project.members.filter(id=request.user.id).exists() or 
                project.created_by == request.user):
            return Response(
                {'error': 'You are not a member of this project'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        # Issue metrics
        total_issues = Issue.objects.filter(project=project).count()
        closed_issues = Issue.objects.filter(project=project, is_resolved=True).count()
        open_issues = total_issues - closed_issues
        
        # Team metrics
        team_size = project.members.count() + 1
        active_members = UserProductivityMetrics.objects.filter(
            project=project,
            date__gte=timezone.now().date() - timedelta(days=30)
        ).values('user').distinct().count()
        
        # Priority distribution
        priority_dist = Issue.objects.filter(project=project).values('priority').annotate(count=Count('id'))
        
        # Issue type distribution
        type_dist = Issue.objects.filter(project=project).values('issue_type').annotate(count=Count('id'))
        
        return Response({
            'issues': {
                'total': total_issues,
                'closed': closed_issues,
                'open': open_issues,
                'closure_rate': round((closed_issues / total_issues * 100), 2) if total_issues > 0 else 0,
                'priority_distribution': list(priority_dist),
                'type_distribution': list(type_dist),
            },
            'team': {
                'total_members': team_size,
                'active_members': active_members,
                'activity_rate': round((active_members / team_size * 100), 2) if team_size > 0 else 0,
            },
            'metrics': {
                'average_resolution_time': self._get_avg_resolution_time(project),
                'defect_rate': self._get_defect_rate(project),
            }
        }, status=status.HTTP_200_OK)
    
    @action(
        detail=False,
        methods=['GET'],
        permission_classes=[IsAuthenticated],
        url_path='trends',
        url_name='trends'
    )
    def trends(self, request, project_id=None):
        """
        Get trend analysis for project.
        """
        project = self.get_project()
        
        # Check if user is project member
        if not (project.members.filter(id=request.user.id).exists() or 
                project.created_by == request.user):
            return Response(
                {'error': 'You are not a member of this project'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        # Get data for last 30 days
        days = 30
        start_date = timezone.now().date() - timedelta(days=days)
        
        # Issues created per day
        issue_trends = []
        for i in range(days):
            date = start_date + timedelta(days=i)
            count = Issue.objects.filter(
                project=project,
                created_at__date=date
            ).count()
            issue_trends.append({
                'date': date,
                'issues_created': count
            })
        
        # Issues closed per day
        for trend in issue_trends:
            count = Issue.objects.filter(
                project=project,
                resolution_date__date=trend['date'],
                is_resolved=True
            ).count()
            trend['issues_closed'] = count
        
        return Response({
            'period': {
                'start': start_date,
                'end': timezone.now().date(),
                'days': days
            },
            'trends': issue_trends
        }, status=status.HTTP_200_OK)
    
    def _get_avg_resolution_time(self, project):
        """Calculate average resolution time."""
        resolved_issues = Issue.objects.filter(
            project=project,
            is_resolved=True,
            resolution_date__isnull=False
        )
        
        times = []
        for issue in resolved_issues:
            if issue.created_at and issue.resolution_date:
                delta = (issue.resolution_date - issue.created_at).total_seconds() / 3600
                times.append(delta)
        
        return int(sum(times) / len(times)) if times else 0
    
    def _get_defect_rate(self, project):
        """Calculate defect rate."""
        total = Issue.objects.filter(project=project).count()
        bugs = Issue.objects.filter(project=project, issue_type='BUG').count()
        
        return round((bugs / total * 100), 2) if total > 0 else 0