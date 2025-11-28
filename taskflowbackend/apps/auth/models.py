"""
User models for TaskFlow authentication.
"""

from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
from django.utils import timezone


class UserManager(BaseUserManager):
    """
    Custom user manager for TaskFlow.
    """
    
    def create_user(self, email, password=None, **extra_fields):
        """
        Create and save a regular user with the given email and password.
        """
        if not email:
            raise ValueError('The Email field must be set')
        
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user
    
    def create_superuser(self, email, password=None, **extra_fields):
        """
        Create and save a superuser with the given email and password.
        """
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('role', User.SCRUM_MASTER)
        
        if extra_fields.get('is_staff') is not True:
            raise ValueError('Superuser must have is_staff=True.')
        if extra_fields.get('is_superuser') is not True:
            raise ValueError('Superuser must have is_superuser=True.')
        
        return self.create_user(email, password, **extra_fields)


class User(AbstractBaseUser, PermissionsMixin):
    """
    Custom User model for TaskFlow with role-based access control.
    """
    
    class Role(models.TextChoices):
        SCRUM_MASTER = 'SCRUM_MASTER', 'Scrum Master'
        EMPLOYEE = 'EMPLOYEE', 'Employee'
    
    # Personal Information
    name = models.CharField(
        max_length=255,
        help_text='Full name of the user'
    )
    email = models.EmailField(
        unique=True,
        help_text='Email address of the user'
    )
    avatar_url = models.URLField(
        blank=True,
        null=True,
        help_text='URL to user avatar image'
    )
    
    # Role and Permissions
    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.EMPLOYEE,
        help_text='User role in the system'
    )
    
    # Account Status
    is_active = models.BooleanField(
        default=True,
        help_text='Whether the user account is active'
    )
    is_staff = models.BooleanField(
        default=False,
        help_text='Whether the user can access admin site'
    )
    
    # Timestamps
    created_at = models.DateTimeField(
        auto_now_add=True,
        help_text='Date and time when user was created'
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        help_text='Date and time when user was last updated'
    )
    last_login = models.DateTimeField(
        null=True,
        blank=True,
        help_text='Date and time of last login'
    )
    
    # User Manager
    objects = UserManager()
    
    # Meta Information
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['name']
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = 'User'
        verbose_name_plural = 'Users'
        indexes = [
            models.Index(fields=['email']),
            models.Index(fields=['role']),
            models.Index(fields=['-created_at']),
        ]
    
    def __str__(self):
        return f"{self.name} ({self.email})"
    
    def get_full_name(self):
        """Return the user's full name."""
        return self.name
    
    def get_short_name(self):
        """Return the user's short name (first name)."""
        return self.name.split()[0] if self.name else ''
    
    @property
    def is_scrum_master(self):
        """Check if user is a Scrum Master."""
        return self.role == self.Role.SCRUM_MASTER
    
    @property
    def is_employee(self):
        """Check if user is an Employee."""
        return self.role == self.Role.EMPLOYEE
    
    def update_last_login(self):
        """Update last login timestamp."""
        self.last_login = timezone.now()
        self.save(update_fields=['last_login'])