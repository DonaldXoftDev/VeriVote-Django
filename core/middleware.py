from django.contrib import messages
from django.db import IntegrityError
from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect

from .exceptions import VerivoteBaseException


class VerivoteExceptionMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request: HttpRequest) -> HttpResponse:
        return self.get_response(request)

    def process_exception(
        self, request: HttpRequest,
        exception: Exception
    ) -> HttpResponse| None:
        if isinstance(exception, VerivoteBaseException):
            messages.error(request, exception.message)

            target = (
                exception.redirect_to
                or request.META.get('HTTP_REFERER')
                or 'home'
            )
            return redirect(target)


        if isinstance(exception, IntegrityError):
            messages.error(request, 'A databse conflict occured')
            return redirect(request.META.get('HTTP_REFERER') or 'home')

        return None
