from django.urls import path
from .views import (
    TaskCreateView,
    MyTasksView,
    TaskStatusUpdateView,
    DashboardView
)

urlpatterns = [

    path(
        "create/",
        TaskCreateView.as_view(),
        name="task-create"
    ),
    path(
    "my-tasks/",
    MyTasksView.as_view(),
    name="my-tasks"
    ),
    path(
    "update-status/<int:pk>/",
    TaskStatusUpdateView.as_view(),
    name="update-status"
    ),
    path(
    "dashboard/",
    DashboardView.as_view(),
    name="dashboard"
    ),
]