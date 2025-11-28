"""
URL configuration for sprints app.
"""

from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import SprintViewSet

app_name = 'sprints'

router = DefaultRouter()
router.register(
    r'projects/(?P<project_id>\d+)/sprints',
    SprintViewSet,
    basename='sprint'
)

urlpatterns = router.urls