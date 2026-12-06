from django.contrib import messages
from django.contrib.auth import login
from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect, render

from core.exceptions import VerivoteBaseException
from core.helpers import redirect_logged_in_user_by_role
from verivote.forms.login import LoginForm
from verivote.forms.register import RegisterForm
from verivote.services.register import AuthService


def register_view(request: HttpRequest) -> HttpResponse:
    if request.method != 'POST':
        return render(request, 'register.html', {'form': RegisterForm()})

    form = RegisterForm(request.POST)
    if not form.is_valid():
        error_msg = next(iter(form.errors.values()))[0]
        messages.error(request, error_msg)
        return render(request, 'register.html', {'form': form})

    try:
        user = AuthService.register_organizer(
            email=form.cleaned_data['email'],
            password=form.cleaned_data['password'],
            org_name=form.cleaned_data['organization'],
        )
    except VerivoteBaseException as exc:
        messages.error(request, exc.message)
        return render(request, 'register.html', {'form': form})

    login(request, user)
    messages.success(request, 'Registration successful! Your account is pending admin approval.')
    return redirect('organizer-lobby')


def login_view(request: HttpRequest) -> HttpResponse:
    if request.method != 'POST':
        return render(request, 'login.html', {'form': LoginForm()})

    form = LoginForm(request.POST)
    if not form.is_valid():
        error_msg = next(iter(form.errors.values()))[0]
        messages.error(request, error_msg)
        return render(request, 'login.html', {'form': form})

    try:
        user = AuthService.login_user(
            request,
            form.cleaned_data['email'],
            form.cleaned_data['password'],
        )
    except VerivoteBaseException as exc:
        messages.error(request, exc.message)
        return render(request, 'login.html', {'form': form})

    login(request, user)
    messages.success(request, 'Signed in successfully.')
    return redirect_logged_in_user_by_role(user)



def logout_view(request: HttpRequest) -> HttpResponse:
    return render(request, 'logout.html')


