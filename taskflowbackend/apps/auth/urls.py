"""
URL configuration for auth app.
"""

from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import AuthViewSet, UserViewSet

app_name = 'auth'

router = DefaultRouter()
router.register(r'users', UserViewSet, basename='user')

urlpatterns = [
    # Auth endpoints
    path('register/', AuthViewSet.as_view({'post': 'register'}), name='register'),
    path('login/', AuthViewSet.as_view({'post': 'login'}), name='login'),
    path('logout/', AuthViewSet.as_view({'post': 'logout'}), name='logout'),
    path('token/refresh/', AuthViewSet.as_view({'post': 'refresh_token'}), name='token_refresh'),
    path('me/', AuthViewSet.as_view({'get': 'current_user', 'put': 'update_current_user'}), name='current_user'),
    path('change-password/', AuthViewSet.as_view({'post': 'change_password'}), name='change_password'),
]

# Add router URLs
urlpatterns += router.urls