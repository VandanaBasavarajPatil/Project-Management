"""
URL configuration for board app.
"""

from django.urls import path
from .views import BoardViewSet

app_name = 'board'

urlpatterns = [
    path('projects/<int:project_id>/board/view/', BoardViewSet.as_view({'get': 'view'}), name='board_view'),
    path('projects/<int:project_id>/board/move-issue/', BoardViewSet.as_view({'post': 'move_issue'}), name='move_issue'),
    path('projects/<int:project_id>/board/bulk-move/', BoardViewSet.as_view({'post': 'bulk_move'}), name='bulk_move'),
    path('projects/<int:project_id>/board/config/', BoardViewSet.as_view({'get': 'config', 'put': 'config'}), name='board_config'),
    path('projects/<int:project_id>/board/column-order/', BoardViewSet.as_view({'get': 'column_order', 'post': 'column_order'}), name='column_order'),
]