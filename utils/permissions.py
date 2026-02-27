from rest_framework.permissions import BasePermission

class IsCompany(BasePermission):
    def has_permission(self, request, view):
        return request.user.role == 'company'


class IsStudent(BasePermission):
    def has_permission(self, request, view):
        return request.user.role == 'student'