from django.shortcuts import get_object_or_404

from config.redis_client import redis_client

from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .base import BaseAPIView
from .authentication import APIKeyAuthentication
from .models import APIKey
from .serializers import APIKeyCreateSerializer
from .services import create_api_key, rotate_api_key

from apps.organizations.permissions import IsOrganizationAdminOrOwner
from apps.projects.models import Project
from drf_spectacular.utils import extend_schema

class APIKeyCreateAPIView(APIView):

    permission_classes = [
        IsAuthenticated,
        IsOrganizationAdminOrOwner,
    ]

    @extend_schema(
        request=APIKeyCreateSerializer,
    )
    def post(self, request, project_id):

        project = get_object_or_404(
            Project,
            id=project_id,
        )

        self.check_object_permissions(
            request,
            project,
        )

        serializer = APIKeyCreateSerializer(
            data=request.data,
        )

        serializer.is_valid(
            raise_exception=True,
        )

        api_key, raw_key = create_api_key(
            project=project,
            name=serializer.validated_data["name"],
            user=request.user,
        )

        return Response(
            {
                "id": api_key.id,
                "name": api_key.name,
                "prefix": api_key.prefix,
                "api_key": raw_key,
                "message": "Copy this API key now. It won't be shown again.",
            },
            status=status.HTTP_201_CREATED,
        )
class APIKeyRotateAPIView(APIView):

    permission_classes = [
        IsAuthenticated,
        IsOrganizationAdminOrOwner,
    ]

    def post(self, request, pk):

        api_key = get_object_or_404(
            APIKey,
            pk=pk,
        )

        self.check_object_permissions(
            request,
            api_key.project,
        )

        new_api_key, raw_key = rotate_api_key(
            api_key=api_key,
            user=request.user,
        )

        return Response(
            {
                "id": new_api_key.id,
                "name": new_api_key.name,
                "prefix": new_api_key.prefix,
                "api_key": raw_key,
                "message": "API Key rotated successfully.",
            },
            status=status.HTTP_200_OK,
        )


class TestAPIKeyAPIView(BaseAPIView):

    authentication_classes = [
        APIKeyAuthentication,
    ]

    def get(self, request):

        return Response(
            {
                "message": "API Key is valid",
                "project": request.api_key.project.name,
                "organization": request.api_key.project.organization.name,
            }
        )


class RedisTestAPIView(BaseAPIView):

    authentication_classes = []
    permission_classes = []

    def get(self, request):

        redis_client.set(
            "username",
            "Avni",
        )

        username = redis_client.get(
            "username",
        )

        return Response(
            {
                "message": "Redis Connected Successfully!",
                "username": username,
            }
        )