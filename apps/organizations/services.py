from config.redis_client import redis_client
from apps.organizations.models import Invoice

class PlanService:

    CACHE_TTL = 3600  

    @classmethod
    def get_rate_limit(cls, organization):

        redis_key = f"plan_limit:{organization.id}"

  
        cached_limit = redis_client.get(redis_key)

        if cached_limit:
            return int(cached_limit)

      
        limit = organization.plan.requests_per_minute

       
        redis_client.set(
            redis_key,
            limit,
            ex=cls.CACHE_TTL
        )

        return limit
    
from django.db.models import Count

from apps.api_keys.models import UsageLog


def calculate_usage(organization, start_date, end_date):

    return UsageLog.objects.filter(
        api_key__project__organization=organization,
        created_at__date__gte=start_date,
        created_at__date__lte=end_date,
    ).count()


def calculate_invoice_amount(organization):
    if not organization.plan:
        return 0

    return organization.plan.monthly_price


from apps.organizations.models import Invoice


def create_invoice(organization, start_date, end_date):

    existing_invoice = Invoice.objects.filter(
        organization=organization,
        billing_period_start=start_date,
        billing_period_end=end_date,
    ).first()

    if existing_invoice:
        return existing_invoice

    total_requests = calculate_usage(
        organization,
        start_date,
        end_date,
    )

    amount = calculate_invoice_amount(
        organization,
    )

    invoice = Invoice.objects.create(
        organization=organization,
        billing_period_start=start_date,
        billing_period_end=end_date,
        total_requests=total_requests,
        amount=amount,
    )

    return invoice