from rest_framework.permissions import BasePermission

from .models import Membership


class IsOrganizationAdminOrOwner(BasePermission):

    allowed_roles = [
        Membership.Role.OWNER,
        Membership.Role.ADMIN,
    ]

    def has_permission(self, request, view):
        return (
            request.user
            and request.user.is_authenticated
        )

    def has_object_permission(self, request, view, obj):

        organization = obj.organization

        membership = Membership.objects.filter(
            user=request.user,
            organization=organization,
        ).first()

        if not membership:
            return False

        user_role = membership.role.lower()

        allowed_roles = [
            role.value.lower()
            for role in self.allowed_roles
        ]

        return user_role in allowed_roles


class IsProjectMember(BasePermission):

    def has_permission(self, request, view):
        return (
            request.user
            and request.user.is_authenticated
        )

    def has_object_permission(self, request, view, obj):

        return Membership.objects.filter(
            user=request.user,
            organization=obj.organization,
        ).exists()