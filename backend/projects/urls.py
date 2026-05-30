from django.urls import path
from .views import (
    AddMemberView,
    ProjectCreateView,
    ProjectListView
)

urlpatterns = [
    path(
        "create/",
        ProjectCreateView.as_view(),
        name="project-create"
    ),

    path(
        "list/",
        ProjectListView.as_view(),
        name="project-list"
    ),

    path(
    "add-member/",
    AddMemberView.as_view(),
    name="add-member"
    ),
]