from rest_framework.permissions import BasePermission

class IsClient(BasePermission):
    """Allow access only to clients."""
    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated and request.user.user_type == "client")


class IsSupplier(BasePermission):
    """Allow access only to suppliers."""
    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated and request.user.user_type == "supplier")


class IsAdmin(BasePermission):
    """Allow access only to admin users."""
    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated and request.user.user_type == "admin")


class IsClientOrAdmin(BasePermission):
    """Allow access to clients or admins."""
    def has_permission(self, request, view):
        user = request.user
        return bool(user and user.is_authenticated and (user.user_type == "client" or user.user_type == "admin"))


class IsClientSupplierOrAdmin(BasePermission):
    """Allow access to clients, suppliers, or admins (for read-only actions)."""
    def has_permission(self, request, view):
        user = request.user
        return bool(user and user.is_authenticated and (user.user_type in ["client", "supplier", "admin"] or user.is_staff))