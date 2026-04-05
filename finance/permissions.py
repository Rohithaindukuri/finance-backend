from rest_framework.permissions import BasePermission

class RoleBasedPermission(BasePermission):

    def has_permission(self, request, view):
        user = request.user

        # If not logged in
        if not user.is_authenticated:
            return False

        # Admin → full access
        if user.role == 'admin':
            return True

        # Analyst → only GET
        if user.role == 'analyst':
            return request.method in ['GET']

        # Viewer → only GET
        if user.role == 'viewer':
            return request.method in ['GET']

        return False