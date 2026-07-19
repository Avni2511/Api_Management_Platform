from django.contrib import admin
from .models import APIKey
from .services import create_api_key
from .models import APIKey, UsageLog, AuditLog

@admin.register(APIKey)
class APIKeyAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "project",
        "prefix",
        "is_active",
        "created_at",
    )

    readonly_fields = (
        "prefix",
        "hashed_key",
        "created_at",
        "last_used_at",
    )

    def save_model(self, request, obj, form, change):

        if not change:
            api_key, raw_key = create_api_key(
                project=obj.project,
                name=obj.name,
            )

            self.message_user(
                request,
                f"API Key (copy now, it won't be shown again): {raw_key}"
            )

        else:
            super().save_model(request, obj, form, change)


from .models import APIKey, UsageLog

@admin.register(UsageLog)
class UsageLogAdmin(admin.ModelAdmin):
    list_display = (
        "api_key",
        "endpoint",
        "method",
        "status_code",
        "created_at",
    )

@admin.register(AuditLog)
class AuditLogAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "user",
        "organization",
        "action",
        "api_key",
        "created_at",
    )

    list_filter = (
        "action",
        "organization",
        "created_at",
    )

    search_fields = (
        "user__username",
        "organization__name",
        "api_key__name",
    )