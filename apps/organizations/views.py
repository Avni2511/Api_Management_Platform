from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404
from .models import Organization, Membership
from .serializers import OrganizationSerializer
from .serializers import InvoiceCreateSerializer
from apps.organizations.permissions import IsOrganizationAdminOrOwner
from .models import Organization, Invoice



class OrganizationCreateAPIView(generics.CreateAPIView):
    serializer_class = OrganizationSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):

        organization = serializer.save()

        Membership.objects.create(
            organization=organization,
            user=self.request.user,
            role="OWNER",
        )

from datetime import date

from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Organization
from .services import create_invoice


class InvoiceCreateAPIView(APIView):

    permission_classes = [
        IsAuthenticated,
        IsOrganizationAdminOrOwner,
    ]

    def post(self, request, organization_id):

        organization = get_object_or_404(
            Organization,
            id=organization_id,
        )

        self.check_object_permissions(
            request,
            organization,
        )

        serializer = InvoiceCreateSerializer(
            data=request.data
        )

        serializer.is_valid(
            raise_exception=True
        )

        invoice = create_invoice(
            organization=organization,
            start_date=serializer.validated_data[
                "billing_period_start"
            ],
            end_date=serializer.validated_data[
                "billing_period_end"
            ],
        )

        return Response({
            "id": invoice.id,
            "organization": invoice.organization.name,
            "billing_period_start": invoice.billing_period_start,
            "billing_period_end": invoice.billing_period_end,
            "total_requests": invoice.total_requests,
            "amount": invoice.amount,
            "status": invoice.status,
        })
    

class InvoiceListAPIView(APIView):

    permission_classes = [
        IsAuthenticated,
        IsOrganizationAdminOrOwner,
    ]

    def get(self, request, organization_id):

        organization = get_object_or_404(
            Organization,
            id=organization_id,
        )

        self.check_object_permissions(
            request,
            organization,
        )

        invoices = Invoice.objects.filter(
            organization=organization,
        ).order_by("-created_at")

        return Response([
            {
                "id": invoice.id,
                "organization": invoice.organization.name,
                "billing_period_start": invoice.billing_period_start,
                "billing_period_end": invoice.billing_period_end,
                "total_requests": invoice.total_requests,
                "amount": invoice.amount,
                "status": invoice.status,
            }
            for invoice in invoices
        ])