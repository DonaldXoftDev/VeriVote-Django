from django.http import HttpRequest, HttpResponse
from django.shortcuts import render


def register_view(request: HttpRequest) -> HttpResponse:
    return render(request, 'register.html')

def login_view(request: HttpRequest) -> HttpResponse:
    return render(request, 'login.html')

def logout_view(request: HttpRequest) -> HttpResponse:
    return render(request, 'logout.html')


