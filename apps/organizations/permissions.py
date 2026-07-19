from rest_framework.permissions import BasePermission

from .models import Membership


class IsOrganizationAdminOrOwner(BasePermission):

    allowed_roles = [
        Membership.Role.OWNER,
        Membership.Role.ADMIN,
    ]

    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated

    def has_object_permission(self, request, view, obj):
        return Membership.objects.filter(
            user=request.user,
            organization=obj.organization,
            role__in=self.allowed_roles,
        ).exists()


class IsProjectMember(BasePermission):

    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated

    def has_object_permission(self, request, view, obj):
        return Membership.objects.filter(
            user=request.user,
            organization=obj.organization,
        ).exists()