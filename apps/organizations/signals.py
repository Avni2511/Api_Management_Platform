from django.db.models.signals import pre_save
from django.dispatch import receiver

from config.redis_client import redis_client
from .models import Organization


@receiver(pre_save, sender=Organization)
def clear_plan_cache(sender, instance, **kwargs):

    
    if instance.pk is None:
        return

    try:
        old_organization = Organization.objects.get(pk=instance.pk)

    except Organization.DoesNotExist:
        return

    
    if old_organization.plan_id == instance.plan_id:
        return

    
    redis_key = f"plan_limit:{instance.id}"

    redis_client.delete(redis_key)

    print(f"Plan changed. Deleted cache: {redis_key}")