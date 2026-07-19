import hashlib
import secrets
from django.conf import settings
from django.db import models
from apps.organizations.models import Organization
from apps.projects.models import Project


class APIKey(models.Model):

    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name="api_keys"
    )

    name = models.CharField(max_length=100)

    prefix = models.CharField(
        max_length=12,
        unique=True,
    )

    hashed_key = models.CharField(
        max_length=64,
        unique=True,
    )

    is_active = models.BooleanField(default=True)

    last_used_at = models.DateTimeField(
        null=True,
        blank=True,
    )

    expires_at = models.DateTimeField(
        null=True,
        blank=True,
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    def __str__(self):
        return f"{self.project.name} - {self.name}"

    @staticmethod
    def generate_key():
        return "ak_live_" + secrets.token_urlsafe(32)

    @staticmethod
    def hash_key(raw_key):
        return hashlib.sha256(
            raw_key.encode()
        ).hexdigest()


class UsageLog(models.Model):

    api_key = models.ForeignKey(
        APIKey,
        on_delete=models.CASCADE,
        related_name="usage_logs",
    )

    endpoint = models.CharField(max_length=255)

    method = models.CharField(max_length=10)

    status_code = models.PositiveIntegerField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.api_key.name} - {self.endpoint}"
    
class AuditLog(models.Model):

    class Action(models.TextChoices):
        API_KEY_CREATED = "api_key_created", "API Key Created"
        API_KEY_ROTATED = "api_key_rotated", "API Key Rotated"

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="audit_logs",
    )

    organization = models.ForeignKey(
        Organization,
        on_delete=models.CASCADE,
        related_name="audit_logs",
    )

    action = models.CharField(
        max_length=50,
        choices=Action.choices,
    )

    api_key = models.ForeignKey(
        APIKey,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="audit_logs",
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user} - {self.action}"