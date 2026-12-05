from uuid import uuid4

from django.contrib.auth.models import AbstractBaseUser, BaseUserManager
from django.db import models
from django.db.models import Q

from .enums import UserRole


class UserManager(BaseUserManager):
    def create_user(
        self, email: str, password: str, **extra_fields
    ) :
        if not email:
            raise ValueError("Email address is required")

        if not password:
            raise ValueError('Password is required')

        email = self.normalize_email(email).strip().lower()
        user = self.model(email=email, **extra_fields)  # self.model == User
        user.set_password(password)  # hashes raw password
        user.save(using=self._db)
        return user

    def create_superuser(
        self, email: str, password: str):
        return self.create_user(
            email,
            password,
            org_name=None,
            role = UserRole.SUPER_ADMIN,
            is_active=True
            )

class User(AbstractBaseUser):
    id = models.UUIDField(primary_key=True, default=uuid4, editable=False)
    email = models.EmailField(max_length=255, unique=True)
    org_name = models.CharField(max_length=150, null=True, blank=True)
    role = models.CharField(
        max_length=20,
        choices=UserRole,
        default=UserRole.ORGANIZER,
    )
    is_active = models.BooleanField(default=False)
    activated_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    USERNAME_FIELD = "email"
    objects = UserManager()
    class Meta:
        db_table = "users"
        constraints = [
            models.CheckConstraint(
                condition=(
                    Q(role=UserRole.SUPER_ADMIN)
                    | (
                        Q(role=UserRole.ORGANIZER)
                        & Q(org_name__isnull=False)
                        & ~Q(org_name="")
                    )
                ),
                name="ck_users_org_name",
            )
        ]

    def __str__(self) -> str:
        return f"{self.email} ({self.role})"

