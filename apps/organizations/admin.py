from django.contrib import admin
from .models import Organization,Membership,Plan
from .models import Invoice


admin.site.register(Plan)
admin.site.register(Organization)
admin.site.register(Membership)
@admin.register(Invoice)
class InvoiceAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "organization",
        "billing_period_start",
        "billing_period_end",
        "total_requests",
        "amount",
        "status",
        "created_at",
    )

    list_filter = (
        "status",
        "organization",
        "created_at",
    )

    search_fields = (
        "organization__name",
    )