from django.urls import path

from .views import (
    ProjectCreateAPIView,
    ProjectAnalyticsAPIView,
)

urlpatterns = [
    path("", ProjectCreateAPIView.as_view()),
    path(
        "<int:pk>/analytics/",
        ProjectAnalyticsAPIView.as_view(),
        name="project-analytics",
    ),
]