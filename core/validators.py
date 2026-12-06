import re

from django.core.exceptions import ValidationError


class PasswordComplexityValidator:
    def validate(self, password: str, user=None) -> None:
        errors = []

        if not re.search(r'[A-Z]', password):
            errors.append(
                ValidationError(
                    'Password must contain at least one uppercase letter.',
                    code='password_no_upper',
                )
            )
        if not re.search(r'[a-z]', password):
            errors.append(
                ValidationError(
                    'Password must contain at least one lowercase letter.',
                    code='password_no_lower',
                )
            )
        if not re.search(r'\d', password):
            errors.append(
                ValidationError(
                    'Password must contain at least one number.',
                    code='password_no_number',
                )
            )
        if not re.search(r'[^A-Za-z0-9]', password):
            errors.append(
                ValidationError(
                    'Password must contain at least one symbol.',
                    code='password_no_symbol',
                )
            )

        if errors:
            raise ValidationError(errors)

    def get_help_text(self) -> str:
        return (
            'Your password must contain at least one uppercase letter, '
            'one lowercase letter, one number, and one symbol.'
        )
