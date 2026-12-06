import pytest

from core.constants import ORGANIZER_REGISTERED
from core.exceptions import ConflictError
from verivote.models import AuditLog, User, UserRole
from verivote.services.register import AuthService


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
    assert audit_log.details == {'org_name': data['org_name'], 'email': data['email']}
    assert AuditLog.objects.count() == 1


@pytest.mark.django_db
def test_register_organizer_duplicate_email_raises_conflict(
    registered_organizer: User,
    user_detail_dict: dict[str, str],
):
    with pytest.raises(ConflictError, match='Email already exists'):
        AuthService.register_organizer(
            user_detail_dict['email'].upper(),
            user_detail_dict['password'],
            'Other Org',
        )

    assert User.objects.count() == 1
    assert AuditLog.objects.count() == 1
