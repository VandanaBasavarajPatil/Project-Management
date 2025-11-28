
"""
Celery tasks for analytics app.
"""

from celery import shared_task
from django.utils import timezone
from datetime import timedelta, datetime

from apps.projects.models import Project
from apps.issues.models import Issue
from apps.sprints.models import Sprint
from .models import BehavioralEvent, UserProductivityMetrics, Suggestion
from .services import AnalyticsEngine, SuggestionGenerator, ProductivityAnalyzer


@shared_task
def calculate_project_metrics_task(project_id):
    """
    Calculate and save project metrics.
    """
    try:
        project = Project.objects.get(id=project_id)
        engine = AnalyticsEngine(project)
        metrics = engine.calculate_project_metrics()
        
        return f"Metrics calculated for project {project_id}"
    except Project.DoesNotExist:
        return f"Project {project_id} not found"
    except Exception as e:
        return f"Error calculating metrics: {str(e)}"


@shared_task
def generate_suggestions_task(project_id):
    """
    Generate AI suggestions for project.
    """
    try:
        project = Project.objects.get(id=project_id)
        generator = SuggestionGenerator(project)
        suggestions_data = generator.generate_suggestions()
        
        # Save suggestions
        for suggestion_data in suggestions_data:
            Suggestion.objects.create(
                project=project,
                suggestion_type=suggestion_data['type'],
                priority=suggestion_data['priority'],
                title=suggestion_data['title'],
                description=suggestion_data['description'],
                recommended_action=suggestion_data.get('action', ''),
            )
        
        return f"Generated {len(suggestions_data)} suggestions for project {project_id}"
    except Project.DoesNotExist:
        return f"Project {project_id} not found"
    except Exception as e:
        return f"Error generating suggestions: {str(e)}"


@shared_task
def calculate_user_productivity_task(user_id, project_id):
    """
    Calculate user productivity metrics for the day.
    """
    try:
        from django.contrib.auth import get_user_model
        User = get_user_model()
        
        user = User.objects.get(id=user_id)
        project = Project.objects.get(id=project_id)
        
        today = timezone.now().date()
        
        # Get today's activity
        issues_created = Issue.objects.filter(
            project=project,
            created_by=user,
            created_at__date=today
        ).count()
        
        issues_closed = Issue.objects.filter(
            project=project,
            assignee=user,
            is_resolved=True,
            resolution_date__date=today
        ).count()
        
        issues_updated = Issue.objects.filter(
            project=project,
            issue_modifications__user=user,
            issue_modifications__timestamp__date=today
        ).distinct().count()
        
        comments_added = Issue.objects.filter(
            project=project,
            comments__author=user,
            comments__created_at__date=today
        ).distinct().count()
        
        # Estimate active time from events
        events = BehavioralEvent.objects.filter(
            project=project,
            user=user,
            timestamp__date=today
        )
        
        active_minutes = sum(e.duration_seconds or 0 for e in events) // 60
        
        # Get or create metrics
        metrics, created = UserProductivityMetrics.objects.get_or_create(
            user=user,
            project=project,
            date=today,
            defaults={
                'issues_created': issues_created,
                'issues_closed': issues_closed,
                'issues_updated': issues_updated,
                'comments_added': comments_added,
                'active_time_minutes': active_minutes,
            }
        )
        
        if not created:
            metrics.issues_created = issues_created
            metrics.issues_closed = issues_closed
            metrics.issues_updated = issues_updated
            metrics.comments_added = comments_added
            metrics.active_time_minutes = active_minutes
            metrics.save()
        
        return f"Calculated productivity metrics for user {user_id} in project {project_id}"
    
    except (User.DoesNotExist, Project.DoesNotExist):
        return f"User or project not found"
    except Exception as e:
        return f"Error calculating productivity: {str(e)}"


@shared_task
def aggregate_daily_metrics_task(project_id):
    """
    Aggregate daily metrics for all project users.
    """
    try:
        project = Project.objects.get(id=project_id)
        
        team_members = list(project.members.all()) + [project.created_by]
        
        count = 0
        for member in team_members:
            calculate_user_productivity_task.delay(member.id, project_id)
            count += 1
        
        return f"Aggregated daily metrics for {count} users in project {project_id}"
    
    except Project.DoesNotExist:
        return f"Project {project_id} not found"


@shared_task
def cleanup_old_events_task():
    """
    Clean up old behavioral events (older than 90 days).
    """
    try:
        cutoff_date = timezone.now() - timedelta(days=90)
        deleted, _ = BehavioralEvent.objects.filter(
            timestamp__lt=cutoff_date
        ).delete()
        
        return f"Deleted {deleted} old behavioral events"
    except Exception as e:
        return f"Error cleaning up events: {str(e)}"


@shared_task
def calculate_burndown_task(sprint_id):
    """
    Calculate burndown metrics for sprint.
    """
    try:
        sprint = Sprint.objects.get(id=sprint_id)
        
        # Get issues in sprint
        issues = Issue.objects.filter(sprint=sprint)
        
        total_points = sprint.planned_points
        completed_points = sum(issue.story_points or 0 for issue in issues if issue.is_resolved)
        remaining_points = total_points - completed_points
        
        # Update sprint
        sprint.completed_points = completed_points
        sprint.save()
        
        return f"Calculated burndown for sprint {sprint_id}"
    
    except Sprint.DoesNotExist:
        return f"Sprint {sprint_id} not found"
    except Exception as e:
        return f"Error calculating burndown: {str(e)}"


@shared_task
def calculate_velocity_task(sprint_id):
    """
    Calculate velocity for completed sprint.
    """
    try:
        sprint = Sprint.objects.get(id=sprint_id)
        
        if sprint.status != 'COMPLETED':
            return f"Sprint {sprint_id} is not completed"
        
        # Get resolved issues
        issues = Issue.objects.filter(sprint=sprint, is_resolved=True)
        velocity = sum(issue.story_points or 0 for issue in issues)
        
        # Update sprint
        sprint.velocity = velocity
        sprint.save()
        
        return f"Calculated velocity for sprint {sprint_id}: {velocity} points"
    
    except Sprint.DoesNotExist:
        return f"Sprint {sprint_id} not found"
    except Exception as e:
        return f"Error calculating velocity: {str(e)}"


@shared_task
def generate_daily_report_task(project_id):
    """
    Generate daily analytics report.
    """
    try:
        project = Project.objects.get(id=project_id)
        
        engine = AnalyticsEngine(project)
        metrics = engine.calculate_project_metrics()
        
        # Generate summary
        report = {
            'date': timezone.now().date().isoformat(),
            'project': project.name,
            'metrics': metrics,
        }
        
        # You can save this to a file, send email, etc.
        return f"Generated daily report for {project.name}"
    
    except Project.DoesNotExist:
        return f"Project {project_id} not found"
    except Exception as e:
        return f"Error generating report: {str(e)}"