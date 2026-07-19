from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from .models import Organization, Membership
from .serializers import OrganizationSerializer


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

    permission_classes = [IsAuthenticated]

    def post(self, request, organization_id):

        organization = Organization.objects.get(
            id=organization_id
        )

        invoice = create_invoice(
            organization=organization,
            start_date=date(2026, 7, 1),
            end_date=date(2026, 7, 31),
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