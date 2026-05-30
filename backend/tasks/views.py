from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .models import Task
from .serializers import TaskSerializer
from django.utils import timezone
from rest_framework.views import APIView
from accounts.permissions import IsAdminUserRole


class TaskCreateView(
    generics.CreateAPIView
):

    queryset = Task.objects.all()

    serializer_class = TaskSerializer

    permission_classes = [
        IsAuthenticated,
        IsAdminUserRole
    ]

class MyTasksView(
    generics.ListAPIView
):

    serializer_class = TaskSerializer

    permission_classes = [
        IsAuthenticated
    ]

    def get_queryset(self):

        return Task.objects.filter(
            assigned_to=self.request.user
        )
    
class TaskStatusUpdateView(
    generics.UpdateAPIView
):

    queryset = Task.objects.all()

    serializer_class = TaskSerializer

    permission_classes = [
        IsAuthenticated
    ]

    def get_queryset(self):

        return Task.objects.filter(
            assigned_to=self.request.user
        )
    
class DashboardView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        tasks = Task.objects.filter(
            assigned_to=request.user
        )

        data = {
            "total_tasks": tasks.count(),

            "todo_tasks":
                tasks.filter(
                    status="TODO"
                ).count(),

            "in_progress_tasks":
                tasks.filter(
                    status="IN_PROGRESS"
                ).count(),

            "done_tasks":
                tasks.filter(
                    status="DONE"
                ).count(),

            "overdue_tasks":
                tasks.filter(
                    due_date__lt=timezone.now().date(),
                    status__in=["TODO", "IN_PROGRESS"]
                ).count()
        }

        return Response(data)