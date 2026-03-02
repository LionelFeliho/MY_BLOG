from __future__ import annotations

from rest_framework.permissions import SAFE_METHODS, BasePermission


class IsAdminOrEditorOrReadOnly(BasePermission):
    """
    Allow public read access while restricting writes to admin/editor groups.
    """

    def has_permission(self, request, view):  # type: ignore[no-untyped-def]
        if request.method in SAFE_METHODS:
            return True

        user = request.user
        if not user or not user.is_authenticated:
            return False
        if user.is_superuser:
            return True
        if not user.is_staff:
            return False

        group_names = {group.name.lower() for group in user.groups.all()}
        return bool({"admin", "editor"} & group_names)
