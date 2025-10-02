# Create your views here.

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions
from .models import Task
from .serializers import TaskSerializer, TaskUpdateSerializer, TaskReportSerializer
from .permissions import IsAdminOrSuperAdmin

class TaskListView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        tasks = Task.objects.filter(assigned_to=request.user)
        serializer = TaskSerializer(tasks, many=True)
        return Response(serializer.data)

class TaskUpdateView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def put(self, request, pk):
        try:
            task = Task.objects.get(pk=pk, assigned_to=request.user)
        except Task.DoesNotExist:
            return Response({"error": "Task not found."}, status=status.HTTP_404_NOT_FOUND)

        serializer = TaskUpdateSerializer(task, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "Task updated successfully."})
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class TaskReportView(APIView):
    permission_classes = [permissions.IsAuthenticated, IsAdminOrSuperAdmin]

    def get(self, request, pk):
        try:
            task = Task.objects.get(pk=pk, status='completed')
        except Task.DoesNotExist:
            return Response({"error": "Task not found or not completed."}, status=status.HTTP_404_NOT_FOUND)

        serializer = TaskReportSerializer(task)
        return Response(serializer.data)
