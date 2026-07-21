from celery import shared_task
from django.utils import timezone
from datetime import timedelta

from .models import Organization, Invoice
from apps.api_keys.models import UsageLog


@shared_task
def generate_monthly_invoices():

    today = timezone.now().date()

    current_month_start = today.replace(day=1)

    previous_month_end = current_month_start - timedelta(days=1)

    previous_month_start = previous_month_end.replace(day=1)

    organizations = Organization.objects.all()

    for organization in organizations:

        if organization.plan is None:
            continue

        invoice_exists = Invoice.objects.filter(
            organization=organization,
            billing_period_start=previous_month_start,
            billing_period_end=previous_month_end,
        ).exists()

        if invoice_exists:
            continue

        total_requests = UsageLog.objects.filter(
            api_key__project__organization=organization,
            created_at__date__gte=previous_month_start,
            created_at__date__lte=previous_month_end,
        ).count()

        Invoice.objects.create(
            organization=organization,
            billing_period_start=previous_month_start,
            billing_period_end=previous_month_end,
            total_requests=total_requests,
            amount=organization.plan.monthly_price,
            status=Invoice.Status.PENDING,
        )

    return "Monthly invoices generated successfully"