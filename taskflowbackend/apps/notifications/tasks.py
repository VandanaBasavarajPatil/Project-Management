
"""
Celery tasks for notifications app.
"""

from celery import shared_task
from django.contrib.auth import get_user_model
from django.core.mail import send_mail
from django.template.loader import render_to_string
from django.utils import timezone
from datetime import timedelta
from .models import Notification, EmailNotification, NotificationPreference

User = get_user_model()


@shared_task
def send_email_task(email_notification_id):
    """
    Send an email notification.
    """
    try:
        email_notif = EmailNotification.objects.get(id=email_notification_id)
        
        # Check retry limit
        if email_notif.retry_count >= 3:
            email_notif.status = EmailNotification.EmailStatus.FAILED
            email_notif.error_message = 'Max retry attempts reached'
            email_notif.save()
            return f"Email {email_notification_id} - Max retries reached"
        
        # Send email
        send_mail(
            subject=email_notif.subject,
            message=email_notif.body,
            from_email='noreply@taskflow.local',
            recipient_list=[email_notif.recipient_email],
            html_message=email_notif.body,
            fail_silently=False,
        )
        
        # Mark as sent
        email_notif.status = EmailNotification.EmailStatus.SENT
        email_notif.sent_at = timezone.now()
        email_notif.save()
        
        return f"Email {email_notification_id} sent successfully"
    
    except Exception as e:
        email_notif = EmailNotification.objects.get(id=email_notification_id)
        email_notif.retry_count += 1
        email_notif.error_message = str(e)
        email_notif.save()
        raise


@shared_task
def send_notification_batch(notification_ids):
    """
    Send a batch of notifications.
    """
    for notification_id in notification_ids:
        try:
            notification = Notification.objects.get(id=notification_id)
            
            # Check user preferences
            try:
                prefs = notification.recipient.notification_preference
                
                # Check quiet hours
                now = timezone.now().time()
                if prefs.quiet_hours_enabled:
                    if prefs.quiet_hours_start <= now <= prefs.quiet_hours_end:
                        continue
                
                # Check notification type preference
                if notification.notification_type == 'COMMENT_REPLY' and not prefs.email_on_comment_reply:
                    continue
                if notification.notification_type == 'ISSUE_ASSIGNED' and not prefs.email_on_issue_assigned:
                    continue
                if notification.notification_type == 'STATUS_CHANGED' and not prefs.email_on_status_changed:
                    continue
                if notification.notification_type == 'ISSUE_MENTIONED' and not prefs.email_on_mention:
                    continue
            
            except:
                pass  # Use defaults if no preference
            
            # Create email notification
            email_notif = EmailNotification.objects.create(
                recipient_email=notification.recipient.email,
                recipient_user=notification.recipient,
                subject=notification.title,
                body=notification.message,
            )
            
            # Queue for sending
            send_email_task.delay(email_notif.id)
        
        except Notification.DoesNotExist:
            continue
    
    return f"Queued {len(notification_ids)} notifications for sending"


@shared_task
def cleanup_old_notifications():
    """
    Delete old notifications (older than 30 days).
    """
    cutoff_date = timezone.now() - timedelta(days=30)
    deleted, _ = Notification.objects.filter(
        created_at__lt=cutoff_date,
        is_read=True
    ).delete()
    
    return f"Deleted {deleted} old notifications"


@shared_task
def generate_daily_digest_task(user_id):
    """
    Generate and send daily digest email.
    """
    try:
        user = User.objects.get(id=user_id)
        
        # Check if user has digest enabled
        try:
            prefs = user.notification_preference
            if not prefs.email_digest_enabled:
                return f"Digest disabled for user {user_id}"
        except:
            pass  # Use default (enabled)
        
        # Get notifications from last 24 hours
        cutoff_time = timezone.now() - timedelta(days=1)
        notifications = Notification.objects.filter(
            recipient=user,
            created_at__gte=cutoff_time
        ).order_by('-created_at')
        
        if not notifications.exists():
            return f"No notifications for digest - user {user_id}"
        
        # Build digest email
        digest_subject = f"TaskFlow Daily Digest - {timezone.now().strftime('%Y-%m-%d')}"
        
        digest_body = f"""
        <h2>Your Daily TaskFlow Digest</h2>
        <p>Here's a summary of your notifications from the last 24 hours:</p>
        <ul>
        """
        
        for notif in notifications:
            digest_body += f"<li><strong>{notif.title}:</strong> {notif.message}</li>"
        
        digest_body += "</ul><p>Log in to TaskFlow to view more details.</p>"
        
        # Create email notification
        email_notif = EmailNotification.objects.create(
            recipient_email=user.email,
            recipient_user=user,
            subject=digest_subject,
            body=digest_body,
        )
        
        # Queue for sending
        send_email_task.delay(email_notif.id)
        
        return f"Daily digest queued for user {user_id}"
    
    except User.DoesNotExist:
        return f"User {user_id} not found"


@shared_task
def send_test_email_task(user_id):
    """
    Send a test email to verify configuration.
    """
    try:
        user = User.objects.get(id=user_id)
        
        test_subject = "TaskFlow - Test Email"
        test_body = f"""
        <h2>Test Email from TaskFlow</h2>
        <p>Hello {user.name},</p>
        <p>This is a test email to verify your notification settings.</p>
        <p>If you received this email, your email notifications are working correctly.</p>
        <p>Best regards,<br>TaskFlow Team</p>
        """
        
        # Create email notification
        email_notif = EmailNotification.objects.create(
            recipient_email=user.email,
            recipient_user=user,
            subject=test_subject,
            body=test_body,
        )
        
        # Queue for sending
        send_email_task.delay(email_notif.id)
        
        return f"Test email queued for user {user_id}"
    
    except User.DoesNotExist:
        return f"User {user_id} not found"