from django.urls import path
from .views import health, version, ProjectListCreateView, ProjectDetailView

urlpatterns = [
    path('health/', health),
    path('version/', version),
    path('projects/', ProjectListCreateView.as_view()),
    path('projects/<int:pk>/', ProjectDetailView.as_view()),
]