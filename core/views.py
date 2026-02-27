from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import generics
from django.conf import settings
from .models import Project
from .serializers import ProjectSerializer
@api_view(['GET'])
def health(request):
    return Response({"status": "ok"})
from rest_framework import generics
from .models import Project
from .serializers import ProjectSerializer


class ProjectListCreateView(generics.ListCreateAPIView):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer


class ProjectDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer
    from django.conf import settings

@api_view(['GET'])
def version(request):
    return Response({
        "app_name": "devops-api",
        "version": "1.0.0",
        "debug": settings.DEBUG
    })