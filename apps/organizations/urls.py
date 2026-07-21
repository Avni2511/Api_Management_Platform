from django.urls import path
from .views import (
    OrganizationCreateAPIView,
    InvoiceCreateAPIView,
    InvoiceListAPIView,
)


urlpatterns = [
    path(
        "",
        OrganizationCreateAPIView.as_view(),
        name="organization-create",
    ),
    path(
        "<int:organization_id>/invoices/",
        InvoiceCreateAPIView.as_view(),
        name="create-invoice",
    ),
    path(
        "<int:organization_id>/invoices/list/",
        InvoiceListAPIView.as_view(),
        name="invoice-list",
    ),
]