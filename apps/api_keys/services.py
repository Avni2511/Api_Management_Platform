from django.db import transaction

from .models import APIKey, AuditLog


def create_api_key(project, name, user):


    raw_key = APIKey.generate_key()

    
    hashed_key = APIKey.hash_key(raw_key)

    prefix = raw_key[:12]

    api_key = APIKey.objects.create(
        project=project,
        name=name,
        prefix=prefix,
        hashed_key=hashed_key,
    )

    AuditLog.objects.create(
        user=user,
        organization=project.organization,
        action=AuditLog.Action.API_KEY_CREATED,
        api_key=api_key,
    )

    return api_key, raw_key


def authenticate_api_key(raw_key):

    hashed = APIKey.hash_key(raw_key)

    try:
        return APIKey.objects.get(
            hashed_key=hashed,
            is_active=True,
        )
    except APIKey.DoesNotExist:
        return None


@transaction.atomic
def rotate_api_key(api_key, user):

   
    api_key.is_active = False
    api_key.save(update_fields=["is_active"])


    new_api_key, raw_key = create_api_key(
        project=api_key.project,
        name=api_key.name,
        user=user,
    )

    AuditLog.objects.create(
        user=user,
        organization=api_key.project.organization,
        action=AuditLog.Action.API_KEY_ROTATED,
        api_key=new_api_key,
    )

    return new_api_key, raw_key