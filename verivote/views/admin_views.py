from django.http import HttpRequest, HttpResponse
from django.shortcuts import render


def admin_panel_view(request: HttpRequest) -> HttpResponse:
    return render(request, 'admin.html')

def activate_organizer_view(request: HttpRequest) -> HttpResponse:
     ...

def suspend_organizer_view(request: HttpRequest) -> HttpResponse:
    ...


