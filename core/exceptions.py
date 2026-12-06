
class VerivoteBaseException(Exception):
    def __init__(self, message: str, redirect_to: str | None = None):
        super().__init__(message)
        self.message = message
        self.redirect_to = redirect_to


class AuthenticationError(VerivoteBaseException):
    pass

class ForbiddenError(VerivoteBaseException):
    pass

class NotFoundError(VerivoteBaseException):
    pass

class ConflictError(VerivoteBaseException):
    pass

class VerivoteValidationError(VerivoteBaseException):
    pass
