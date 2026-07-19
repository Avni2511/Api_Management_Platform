from django.urls import path

from .views import (
    APIKeyCreateAPIView,
    APIKeyRotateAPIView,
    TestAPIKeyAPIView,
    RedisTestAPIView,
)


urlpatterns = [

    path(
        "projects/<int:project_id>/api-keys/",
        APIKeyCreateAPIView.as_view(),
        name="create-api-key",
    ),


    path(
        "api-keys/<int:pk>/rotate/",
        APIKeyRotateAPIView.as_view(),
        name="rotate-api-key",
    ),

  
    path(
        "test/",
        TestAPIKeyAPIView.as_view(),
        name="test-api-key",
    ),


    path(
        "redis-test/",
        RedisTestAPIView.as_view(),
        name="redis-test",
    ),
]