from django.contrib import messages
from django.contrib.auth import login
from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect, render

from verivote.forms.register import RegisterForm
from verivote.services.register import AuthService


def register_view(request: HttpRequest) -> HttpResponse:
    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if not form.is_valid():
            error_msg_str = next(iter(form.erros.values()))[0]
            messages.error(request, error_msg_str)
            return redirect('register')

        user = AuthService.register_organizer(
            email=form.cleaned_data['email'],
            password=form.cleaned_data['password'],
            org_name=form.cleaned_data['organization']
            )
        login(request, user)
        return redirect('organizer-lobby')
    return render(request, 'register.html')

def login_view(request: HttpRequest) -> HttpResponse:
    return render(request, 'login.html')

def logout_view(request: HttpRequest) -> HttpResponse:
    return render(request, 'logout.html')


