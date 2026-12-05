from functools import wraps

from django.contrib import messages
from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect

from verivote.models import UserRole


def super_admin_required(view_func):
    @wraps(view_func)
    def wrapper(request: HttpRequest, *args, **kwargs) -> HttpResponse:
        if not request.user.is_authenticated:
            messages.error(request, 'Please sign in to continue')
            return redirect('login')

        if request.user.role != UserRole.SUPER_ADMIN:
            messages.error(request, "You do not have permission to view this page")
            return redirect('home')

        return view_func(request, *args, **kwargs)
    return wrapper


def active_organizer_required(view_func):
    @wraps(view_func)
    def wrapper(request: HttpRequest, *args, **kwargs):
        if not request.user.is_authenticated:
            messages.error(request, 'Please sign in to continue')
            return redirect('login')

        if request.user.role != UserRole.ORGANIZER:
            messages.error(request, "You do not have permission to view this page")
            return redirect('home')

        if not request.user.is_active:
            return redirect('organizer-lobby')
        return view_func(request, *args, **kwargs)
    return wrapper

