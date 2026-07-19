from django.shortcuts import get_object_or_404
from django.db.models import Count

from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Project
from .serializers import ProjectSerializer
from apps.api_keys.models import UsageLog
from apps.organizations.permissions import (
    IsOrganizationAdminOrOwner,
    IsProjectMember,
)


class ProjectCreateAPIView(generics.CreateAPIView):
    serializer_class = ProjectSerializer

    permission_classes = [
        IsAuthenticated,
        IsOrganizationAdminOrOwner,
    ]

    queryset = Project.objects.all()


class ProjectAnalyticsAPIView(APIView):

    permission_classes = [
        IsAuthenticated,
        IsProjectMember,
    ]

    def get(self, request, pk):

        project = get_object_or_404(
            Project,
            pk=pk,
        )

        # Object-Level Permission Check
        self.check_object_permissions(
            request,
            project,
        )

        usage_logs = UsageLog.objects.filter(
            api_key__project=project
        )

        total_requests = usage_logs.count()

        successful_requests = usage_logs.filter(
            status_code__lt=400
        ).count()

        failed_requests = usage_logs.filter(
            status_code__gte=400
        ).count()

        top_endpoints = (
            usage_logs
            .values("endpoint")
            .annotate(requests=Count("id"))
            .order_by("-requests")
        )

        return Response({
            "project": project.name,
            "total_requests": total_requests,
            "successful_requests": successful_requests,
            "failed_requests": failed_requests,
            "top_endpoints": top_endpoints,
        })