"""
URL configuration for taskflow project.
"""

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # API URLs
    path('api/auth/', include('apps.auth.urls', namespace='auth')),
    path('api/projects/', include('apps.projects.urls', namespace='projects')),
    path('api/issues/', include('apps.issues.urls', namespace='issues')),
    path('api/sprints/', include('apps.sprints.urls', namespace='sprints')),
    path('api/analytics/', include('apps.analytics.urls', namespace='analytics')),
    path('api/notifications/', include('apps.notifications.urls', namespace='notifications')),
    path('api/board/', include('apps.board.urls', namespace='board')),
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)