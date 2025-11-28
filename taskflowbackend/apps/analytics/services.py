
"""
Analytics services - Business logic for calculations and analysis.
"""

from django.db.models import Count, Sum, Avg, Q
from django.utils import timezone
from datetime import timedelta
import pandas as pd
from decimal import Decimal

from apps.issues.models import Issue
from apps.projects.models import Project
from apps.sprints.models import Sprint
from .models import (
    BehavioralEvent,
    UserProductivityMetrics,
    ProjectAnalytics,
    Suggestion,
)


class AnalyticsEngine:
    """
    Main analytics calculation engine.
    """
    
    def __init__(self, project):
        self.project = project
    
    def calculate_project_metrics(self):
        """Calculate all project metrics."""
        metrics = {
            'issues': self._calculate_issue_metrics(),
            'team': self._calculate_team_metrics(),
            'velocity': self._calculate_velocity_metrics(),
            'quality': self._calculate_quality_metrics(),
            'timeline': self._calculate_timeline_metrics(),
        }
        return metrics
    
    def _calculate_issue_metrics(self):
        """Calculate issue-related metrics."""
        issues = Issue.objects.filter(project=self.project)
        
        total = issues.count()
        resolved = issues.filter(is_resolved=True).count()
        open_issues = total - resolved
        
        # By type
        by_type = {}
        for issue_type, label in Issue.IssueType.choices:
            count = issues.filter(issue_type=issue_type).count()
            by_type[label] = count
        
        # By priority
        by_priority = {}
        for priority, label in Issue.Priority.choices:
            count = issues.filter(priority=priority).count()
            by_priority[label] = count
        
        return {
            'total': total,
            'resolved': resolved,
            'open': open_issues,
            'resolution_rate': self._calculate_percentage(resolved, total),
            'by_type': by_type,
            'by_priority': by_priority,
            'average_resolution_hours': self._get_avg_resolution_time(),
        }
    
    def _calculate_team_metrics(self):
        """Calculate team-related metrics."""
        # Total members
        total_members = self.project.members.count() + 1  # +1 for creator
        
        # Active members (last 30 days)
        active_members = UserProductivityMetrics.objects.filter(
            project=self.project,
            date__gte=timezone.now().date() - timedelta(days=30)
        ).values('user').distinct().count()
        
        # Issues per member
        team_members = list(self.project.members.all()) + [self.project.created_by]
        issues_per_member = {}
        for member in team_members:
            count = Issue.objects.filter(
                project=self.project,
                assignee=member
            ).count()
            issues_per_member[member.name] = count
        
        return {
            'total_members': total_members,
            'active_members': active_members,
            'activity_rate': self._calculate_percentage(active_members, total_members),
            'issues_per_member': issues_per_member,
        }
    
    def _calculate_velocity_metrics(self):
        """Calculate sprint velocity metrics."""
        sprints = Sprint.objects.filter(project=self.project, status='COMPLETED')
        
        velocities = []
        for sprint in sprints:
            velocities.append(sprint.velocity)
        
        if not velocities:
            return {
                'average_velocity': 0,
                'max_velocity': 0,
                'min_velocity': 0,
                'sprint_count': 0,
            }
        
        return {
            'average_velocity': int(sum(velocities) / len(velocities)),
            'max_velocity': max(velocities),
            'min_velocity': min(velocities),
            'sprint_count': len(velocities),
        }
    
    def _calculate_quality_metrics(self):
        """Calculate quality-related metrics."""
        issues = Issue.objects.filter(project=self.project)
        
        total = issues.count()
        bugs = issues.filter(issue_type='BUG').count()
        critical = issues.filter(priority='CRITICAL').count()
        
        return {
            'defect_rate': self._calculate_percentage(bugs, total),
            'bug_count': bugs,
            'critical_issues': critical,
        }
    
    def _calculate_timeline_metrics(self):
        """Calculate timeline metrics."""
        issues = Issue.objects.filter(project=self.project)
        
        # Overdue issues
        overdue = issues.filter(
            due_date__lt=timezone.now().date(),
            is_resolved=False
        ).count()
        
        # Due soon (next 7 days)
        due_soon = issues.filter(
            due_date__date__gte=timezone.now().date(),
            due_date__date__lte=timezone.now().date() + timedelta(days=7),
            is_resolved=False
        ).count()
        
        return {
            'overdue_issues': overdue,
            'due_soon': due_soon,
        }
    
    def _get_avg_resolution_time(self):
        """Get average issue resolution time in hours."""
        resolved = Issue.objects.filter(
            project=self.project,
            is_resolved=True,
            resolution_date__isnull=False
        )
        
        times = []
        for issue in resolved:
            if issue.created_at and issue.resolution_date:
                delta = (issue.resolution_date - issue.created_at).total_seconds() / 3600
                times.append(delta)
        
        return int(sum(times) / len(times)) if times else 0
    
    def _calculate_percentage(self, part, total):
        """Calculate percentage."""
        if total == 0:
            return 0
        return round((part / total) * 100, 2)


class ProductivityAnalyzer:
    """
    Analyzes user productivity patterns.
    """
    
    def __init__(self, user, project):
        self.user = user
        self.project = project
    
    def analyze(self, days=30):
        """Analyze user productivity for given period."""
        start_date = timezone.now().date() - timedelta(days=days)
        
        metrics = UserProductivityMetrics.objects.filter(
            user=self.user,
            project=self.project,
            date__gte=start_date
        ).order_by('date')
        
        if not metrics:
            return {
                'user': self.user.name,
                'period_days': days,
                'analysis': None,
            }
        
        # Convert to DataFrame
        data = []
        for m in metrics:
            data.append({
                'date': m.date,
                'issues_created': m.issues_created,
                'issues_closed': m.issues_closed,
                'issues_updated': m.issues_updated,
                'comments_added': m.comments_added,
                'active_time_minutes': m.active_time_minutes,
            })
        
        df = pd.DataFrame(data)
        
        return {
            'user': self.user.name,
            'period_days': days,
            'analysis': {
                'total_created': int(df['issues_created'].sum()),
                'total_closed': int(df['issues_closed'].sum()),
                'total_comments': int(df['comments_added'].sum()),
                'total_active_minutes': int(df['active_time_minutes'].sum()),
                'average_created_per_day': round(df['issues_created'].mean(), 2),
                'average_active_minutes_per_day': round(df['active_time_minutes'].mean(), 2),
                'peak_productivity_day': data[df['issues_created'].idxmax()]['date'].isoformat() if len(df) > 0 else None,
            }
        }


class TrendAnalyzer:
    """
    Analyzes trends in project metrics over time.
    """
    
    def __init__(self, project):
        self.project = project
    
    def analyze_issue_trends(self, days=30):
        """Analyze issue creation and closure trends."""
        start_date = timezone.now().date() - timedelta(days=days)
        
        trends = []
        for i in range(days):
            date = start_date + timedelta(days=i)
            
            created = Issue.objects.filter(
                project=self.project,
                created_at__date=date
            ).count()
            
            closed = Issue.objects.filter(
                project=self.project,
                resolution_date__date=date,
                is_resolved=True
            ).count()
            
            trends.append({
                'date': date,
                'created': created,
                'closed': closed,
                'net_change': created - closed,
            })
        
        return trends
    
    def analyze_velocity_trends(self):
        """Analyze sprint velocity trends."""
        sprints = Sprint.objects.filter(
            project=self.project,
            status='COMPLETED'
        ).order_by('-completed_at')[:10]
        
        trends = []
        for sprint in reversed(sprints):
            trends.append({
                'sprint': sprint.name,
                'velocity': sprint.velocity,
                'planned': sprint.planned_points,
                'completed': sprint.completed_points,
                'efficiency': self._calculate_percentage(sprint.completed_points, sprint.planned_points),
            })
        
        return trends
    
    def _calculate_percentage(self, part, total):
        """Calculate percentage."""
        if total == 0:
            return 0
        return round((part / total) * 100, 2)


class SuggestionGenerator:
    """
    Generates AI-based suggestions from analytics.
    """
    
    def __init__(self, project):
        self.project = project
        self.engine = AnalyticsEngine(project)
    
    def generate_suggestions(self):
        """Generate all applicable suggestions."""
        suggestions = []
        
        metrics = self.engine.calculate_project_metrics()
        
        # Productivity suggestions
        suggestions.extend(self._generate_productivity_suggestions(metrics))
        
        # Risk suggestions
        suggestions.extend(self._generate_risk_suggestions(metrics))
        
        # Opportunity suggestions
        suggestions.extend(self._generate_opportunity_suggestions(metrics))
        
        # Bottleneck suggestions
        suggestions.extend(self._generate_bottleneck_suggestions(metrics))
        
        # Performance suggestions
        suggestions.extend(self._generate_performance_suggestions(metrics))
        
        return suggestions
    
    def _generate_productivity_suggestions(self, metrics):
        """Generate productivity-related suggestions."""
        suggestions = []
        
        team_metrics = metrics['team']
        if team_metrics['activity_rate'] < 50:
            suggestions.append({
                'type': 'PRODUCTIVITY',
                'priority': 'MEDIUM',
                'title': 'Low team activity detected',
                'description': f"Only {team_metrics['activity_rate']}% of team members were active in the last 30 days.",
                'action': 'Consider planning team meetings or sync-ups to boost engagement.',
            })
        
        return suggestions
    
    def _generate_risk_suggestions(self, metrics):
        """Generate risk-related suggestions."""
        suggestions = []
        
        timeline_metrics = metrics['timeline']
        if timeline_metrics['overdue_issues'] > 0:
            suggestions.append({
                'type': 'RISK',
                'priority': 'HIGH',
                'title': 'Overdue issues detected',
                'description': f"{timeline_metrics['overdue_issues']} issues are overdue.",
                'action': 'Review and reassign overdue issues to ensure timely completion.',
            })
        
        quality_metrics = metrics['quality']
        if quality_metrics['critical_issues'] > 0:
            suggestions.append({
                'type': 'RISK',
                'priority': 'CRITICAL',
                'title': 'Critical issues present',
                'description': f"{quality_metrics['critical_issues']} critical issues need attention.",
                'action': 'Prioritize fixing critical issues immediately.',
            })
        
        return suggestions
    
    def _generate_opportunity_suggestions(self, metrics):
        """Generate opportunity-related suggestions."""
        suggestions = []
        
        issue_metrics = metrics['issues']
        if issue_metrics['resolution_rate'] > 80:
            suggestions.append({
                'type': 'OPPORTUNITY',
                'priority': 'LOW',
                'title': 'High resolution rate achieved',
                'description': f"Your team is resolving {issue_metrics['resolution_rate']}% of issues.",
                'action': 'Consider documenting your process for continuous improvement.',
            })
        
        return suggestions
    
    def _generate_bottleneck_suggestions(self, metrics):
        """Generate bottleneck-related suggestions."""
        suggestions = []
        
        timeline_metrics = metrics['timeline']
        if timeline_metrics['due_soon'] > 5:
            suggestions.append({
                'type': 'BOTTLENECK',
                'priority': 'MEDIUM',
                'title': 'High workload coming up',
                'description': f"{timeline_metrics['due_soon']} issues are due in the next 7 days.",
                'action': 'Plan ahead and consider extending some deadlines or adding resources.',
            })
        
        return suggestions
    
    def _generate_performance_suggestions(self, metrics):
        """Generate performance-related suggestions."""
        suggestions = []
        
        issue_metrics = metrics['issues']
        quality_metrics = metrics['quality']
        
        if quality_metrics['defect_rate'] > 20:
            suggestions.append({
                'type': 'PERFORMANCE',
                'priority': 'HIGH',
                'title': 'High defect rate',
                'description': f"Bug rate is {quality_metrics['defect_rate']}% of all issues.",
                'action': 'Increase testing efforts and implement code review processes.',
            })
        
        if issue_metrics['average_resolution_hours'] > 72:
            suggestions.append({
                'type': 'PERFORMANCE',
                'priority': 'MEDIUM',
                'title': 'Long resolution time',
                'description': f"Average issue resolution time is {issue_metrics['average_resolution_hours']} hours.",
                'action': 'Review issue prioritization and team capacity planning.',
            })
        
        return suggestions