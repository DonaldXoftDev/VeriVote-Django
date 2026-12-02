from django.http import HttpRequest, HttpResponse
from django.shortcuts import render


def lobby_view(request: HttpRequest) -> HttpResponse:
    return render(request, 'lobby.html')

def dashboard_view(request: HttpRequest) -> HttpResponse:
    return render(request, 'dashboard.html')
