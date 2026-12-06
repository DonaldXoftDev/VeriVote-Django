from django.http import HttpResponseRedirect
from django.shortcuts import redirect

from verivote.models import User, UserRole


def _redirect_logged_in_user_by_role(user: User) -> HttpResponseRedirect:
    if user.role == UserRole.SUPER_ADMIN:
        return redirect('admin-panel')
    if not user.is_active:
        return redirect('organizer-lobby')
    return redirect('organizer-dashboard')
