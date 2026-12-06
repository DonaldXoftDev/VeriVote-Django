from django.contrib.auth import authenticate
from django.db import transaction

from core.constants import ORGANIZER_REGISTERED, USER_LOGGED_IN
from core.exceptions import AuthenticationError, ConflictError
from verivote.models import AuditLog, User


class AuthService:
    @staticmethod
    @transaction.atomic
    def register_organizer(email: str, password: str, org_name: str)-> User:
        email = email.lower().strip()
        if User.objects.filter(email=email).exists():
            raise ConflictError('Email already exists')

        user = User.objects.create_user(email, password, org_name=org_name)
        AuditLog.objects.create(
            user=user,
            action= ORGANIZER_REGISTERED,
            target_type = 'User',
            target_id = user.id,
            details = {'org_name': org_name, 'email': email}

        )
        return user

    @staticmethod
    @transaction.atomic
    def login_user(request, email: str, password: str) -> User:
        email = email.strip().lower()
        user = authenticate(request, email=email, password=password)

        if user is None:
            raise AuthenticationError('Invalid email or password.')

        AuditLog.objects.create(
            user=user,
            action= USER_LOGGED_IN,
            target_type='User',
            target_id=user.id,
            details={'email': user.email, 'role': user.role},
        )

        return user


