"""
URL configuration for issues app.
"""

from django.urls import path, re_path
from rest_framework.routers import DefaultRouter
from .views import IssueViewSet

app_name = 'issues'

router = DefaultRouter()
router.register(
    r'projects/(?P<project_id>\d+)/issues',
    IssueViewSet,
    basename='issue'
)

urlpatterns = router.urls