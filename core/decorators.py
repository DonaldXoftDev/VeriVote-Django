from functools import wraps

from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect

from core.exceptions import AuthenticationError, ForbiddenError
from verivote.models import UserRole


def super_admin_required(view_func):
    @wraps(view_func)
    def wrapper(request: HttpRequest, *args, **kwargs) -> HttpResponse:
        if not request.user.is_authenticated:
            raise AuthenticationError('Please sign in to continue', 'login')

        if request.user.role != UserRole.SUPER_ADMIN:
            raise ForbiddenError('You do not have permission to view this page', 'home')

        return view_func(request, *args, **kwargs)
    return wrapper


def active_organizer_required(view_func):
    @wraps(view_func)
    def wrapper(request: HttpRequest, *args, **kwargs):
        if not request.user.is_authenticated:
            raise AuthenticationError('Please sign in to continue', 'login')

        if request.user.role != UserRole.ORGANIZER:
            raise ForbiddenError("You don't have the permission to view this page.", 'home')

        if not request.user.is_active:
            return redirect('organizer-lobby')
        return view_func(request, *args, **kwargs)
    return wrapper

