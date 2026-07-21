from rest_framework import serializers
from .models import Organization,Invoice


class OrganizationSerializer(serializers.ModelSerializer):

    class Meta:
        model = Organization
        fields = (
            "id",
            "name",
            "slug",
            "description",
            "created_at",
        )
        read_only_fields = (
            "id",
            "created_at",
        )

class InvoiceCreateSerializer(serializers.ModelSerializer):

    class Meta:
        model = Invoice
        fields = (
            "billing_period_start",
            "billing_period_end",
        )