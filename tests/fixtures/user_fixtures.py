import pytest

from verivote.models import User, UserRole
from verivote.services.register import AuthService


@pytest.fixture
def user_detail_dict() -> dict[str, str]:
    return {
        'org_name': 'Test Org',
        'email': 'test@gmail.com',
        'password': 'TestPassword23#',
    }


@pytest.fixture
def registered_organizer(db, user_detail_dict: dict[str, str]) -> User:
    return AuthService.register_organizer(**user_detail_dict)


@pytest.fixture
def active_organizer(db) -> User:
    return User.objects.create_user(
        email='active.organizer@org.com',
        password='TestPassword23#',
        org_name='Active Org',
        role=UserRole.ORGANIZER,
        is_active=True,
    )


@pytest.fixture
def super_admin(db) -> User:
    return User.objects.create_superuser(
        email='admin@verivote.com',
        password='AdminPassword23#',
    )


@pytest.fixture
def auth_client(client, active_organizer: User):
    client.force_login(active_organizer)
    return client
