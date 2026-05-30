from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from .models import Project
from .serializers import ProjectSerializer

from accounts.permissions import IsAdminUserRole
from .models import (
    Project,
    ProjectMember
)

from .member_serializers import (
    ProjectMemberSerializer
)

class ProjectCreateView(generics.CreateAPIView):

    queryset = Project.objects.all()

    serializer_class = ProjectSerializer

    permission_classes = [
        IsAuthenticated,
        IsAdminUserRole
    ]

class ProjectListView(generics.ListAPIView):

    queryset = Project.objects.all()

    serializer_class = ProjectSerializer

    permission_classes = [
        IsAuthenticated
    ]

class AddMemberView(
    generics.CreateAPIView
):

    queryset = ProjectMember.objects.all()

    serializer_class = (
        ProjectMemberSerializer
    )

    permission_classes = [
        IsAuthenticated,
        IsAdminUserRole
    ]