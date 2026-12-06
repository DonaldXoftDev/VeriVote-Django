from django.contrib import messages
from django.db import IntegrityError
from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect
from django.utils.http import url_has_allowed_host_and_scheme

from .exceptions import VerivoteBaseException


class VerivoteExceptionMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request: HttpRequest) -> HttpResponse:
        return self.get_response(request)

    def process_exception(
        self, request: HttpRequest, exception: Exception
    ) -> HttpResponse | None:
        if isinstance(exception, VerivoteBaseException):
            messages.error(request, exception.message)
            target = exception.redirect_to or self._safe_referer(request)
            return redirect(target)

        if isinstance(exception, IntegrityError):
            messages.error(request, 'A database conflict occurred')
            return redirect(self._safe_referer(request))

        return None

    def _safe_referer(self, request: HttpRequest) -> str:
        referer = request.META.get('HTTP_REFERER')
        if referer and url_has_allowed_host_and_scheme(
            url=referer,
            allowed_hosts={request.get_host()},
            require_https=request.is_secure(),
        ):
            return referer
        return 'home'
