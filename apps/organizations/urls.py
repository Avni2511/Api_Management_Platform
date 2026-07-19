from django.urls import path
from .views import OrganizationCreateAPIView,InvoiceCreateAPIView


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
]