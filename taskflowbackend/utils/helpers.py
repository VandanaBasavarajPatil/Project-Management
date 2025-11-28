"""
Helper functions for the TaskFlow application.
"""

from datetime import datetime, timedelta
import json
from django.utils.text import slugify


def get_date_range(days=7):
    """
    Get date range for analytics queries.
    
    Args:
        days: Number of days from today
        
    Returns:
        Tuple of (start_date, end_date)
    """
    end_date = datetime.now()
    start_date = end_date - timedelta(days=days)
    return start_date, end_date


def generate_issue_key(project_key, issue_number):
    """
    Generate issue key from project key and issue number.
    
    Args:
        project_key: Project short code (e.g., 'PROJ')
        issue_number: Issue number
        
    Returns:
        Issue key (e.g., 'PROJ-1')
    """
    return f"{project_key.upper()}-{issue_number}"


def format_duration(seconds):
    """
    Format seconds into human-readable duration.
    
    Args:
        seconds: Number of seconds
        
    Returns:
        Formatted duration string
    """
    if not seconds:
        return "0m"
    
    hours = seconds // 3600
    minutes = (seconds % 3600) // 60
    
    if hours > 0:
        return f"{hours}h {minutes}m"
    return f"{minutes}m"


def parse_duration_to_seconds(duration_str):
    """
    Parse duration string to seconds.
    
    Args:
        duration_str: Duration string (e.g., '2h 30m', '30m')
        
    Returns:
        Duration in seconds
    """
    total_seconds = 0
    
    # Parse hours
    if 'h' in duration_str:
        hours_part = duration_str.split('h')[0].strip()
        total_seconds += int(hours_part) * 3600
    
    # Parse minutes
    if 'm' in duration_str:
        if 'h' in duration_str:
            minutes_part = duration_str.split('h')[1].split('m')[0].strip()
        else:
            minutes_part = duration_str.split('m')[0].strip()
        total_seconds += int(minutes_part) * 60
    
    return total_seconds


def serialize_datetime(dt):
    """
    Serialize datetime to ISO format string.
    
    Args:
        dt: Datetime object
        
    Returns:
        ISO format datetime string
    """
    if isinstance(dt, datetime):
        return dt.isoformat()
    return dt


def safe_json_loads(json_str, default=None):
    """
    Safely load JSON string.
    
    Args:
        json_str: JSON string
        default: Default value if parsing fails
        
    Returns:
        Parsed JSON or default value
    """
    try:
        return json.loads(json_str)
    except (json.JSONDecodeError, TypeError):
        return default if default is not None else {}


def get_initials(name):
    """
    Get initials from a name.
    
    Args:
        name: Full name
        
    Returns:
        Initials (up to 2 characters)
    """
    if not name:
        return ""
    
    parts = name.split()
    initials = ''.join([part[0].upper() for part in parts if part])
    return initials[:2]


def truncate_string(string, max_length=50, suffix='...'):
    """
    Truncate string to maximum length.
    
    Args:
        string: String to truncate
        max_length: Maximum length
        suffix: Suffix to add if truncated
        
    Returns:
        Truncated string
    """
    if len(string) <= max_length:
        return string
    return string[:max_length - len(suffix)] + suffix


def clean_html(html_string):
    """
    Clean HTML string (basic implementation).
    
    Args:
        html_string: HTML string to clean
        
    Returns:
        Cleaned HTML string
    """
    # For production, use a library like bleach
    # This is a basic placeholder
    return html_string


def get_status_color(status):
    """
    Get color for status.
    
    Args:
        status: Status name
        
    Returns:
        Color code
    """
    status_colors = {
        'BACKLOG': '#DDD',
        'TODO': '#E3E6E8',
        'IN_PROGRESS': '#0079BF',
        'REVIEW': '#FF6B6B',
        'DONE': '#27AE60',
    }
    return status_colors.get(status, '#DDD')


def get_priority_color(priority):
    """
    Get color for priority level.
    
    Args:
        priority: Priority level
        
    Returns:
        Color code
    """
    priority_colors = {
        'LOW': '#4CAF50',
        'MEDIUM': '#FF9800',
        'HIGH': '#FF5722',
        'CRITICAL': '#9C27B0',
    }
    return priority_colors.get(priority, '#999')


def calculate_percentile(values, percentile=50):
    """
    Calculate percentile of a list of values.
    
    Args:
        values: List of numeric values
        percentile: Percentile to calculate (0-100)
        
    Returns:
        Percentile value
    """
    if not values:
        return 0
    
    sorted_values = sorted(values)
    index = (percentile / 100) * (len(sorted_values) - 1)
    
    if index == int(index):
        return sorted_values[int(index)]
    
    lower = sorted_values[int(index)]
    upper = sorted_values[int(index) + 1]
    return lower + (upper - lower) * (index - int(index))