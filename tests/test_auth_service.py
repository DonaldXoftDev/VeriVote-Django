import pytest

from core.constants import ORGANIZER_REGISTERED
from core.exceptions import ConflictError
from verivote.models import AuditLog, User, UserRole
from verivote.services.register import AuthService


@pytest.fixture
def user_detail_dict() -> dict[str, str]:
    return {
        'org_name': "Test Org",
        'email': 'Test@gmail.com'.lower(),
        'password': 'TestPassword23#'
    }

@pytest.mark.django_db
def test_register_organizer_passes(user_detail_dict: dict[str, str]):

    data = user_detail_dict
    user = AuthService.register_organizer(**data)

    assert user.email == data['email']
    assert user.org_name == data['org_name']
    assert user.role == UserRole.ORGANIZER
    assert user.is_active is False
    assert user.password != data['password']
    assert user.check_password(data['password']) is True
    assert User.objects.count() == 1

    audit_log = AuditLog.objects.get(user=user)
    assert audit_log.user == user
    assert audit_log.target_id == user.id
    assert audit_log.target_type == 'User'
    assert audit_log.action == ORGANIZER_REGISTERED
    assert audit_log.details == {"org_name": data['org_name'], "email": data['email']}
    assert AuditLog.objects.count() == 1

@pytest.mark.django_db
def test_register_organizer_duplicate_email_raises_conflict():
    # Arrange: put an existing user in the test DB
    AuthService.register_organizer("alice@org.com", "VeriVote#2026", "Acme")
    # Act + Assert: expect ConflictError to be raised
    with pytest.raises(ConflictError, match="Email already exists"):
        AuthService.register_organizer("ALICE@ORG.COM", "VeriVote#2026", "Other Org")
    # Assert: still only 1 user and 1 audit log
    assert User.objects.count() == 1
    assert AuditLog.objects.count() == 1
