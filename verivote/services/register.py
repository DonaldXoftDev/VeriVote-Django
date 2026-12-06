from django.db import transaction

from core.exceptions import ConflictError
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
            action='ORGANIZER_REGISTERED',
            target_type = 'User',
            target_id = user.id,
            details = {'org_name': org_name, 'email': email}

        )
        return user
