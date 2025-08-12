from rest_framework import permissions

class IsEditor(permissions.BasePermission):
    '''
    Allow access if the authenticated user's username is 'editor' or is_staff.
    Adjust logic here to use groups or roles in a real app.
    '''
    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated and (request.user.username == 'editor' or request.user.is_staff))

class IsModerator(permissions.BasePermission):
    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated and request.user.username == 'moderator')
