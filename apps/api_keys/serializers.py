from rest_framework import serializers

from .models import APIKey


class APIKeyCreateSerializer(serializers.ModelSerializer):

    class Meta:
        model = APIKey
        fields = [
            "name",
        ]