import pytest


@pytest.fixture
def user_detail_dict() -> dict[str, str]:
    return {
        'org_name': "Test Org",
        'email': 'Test@gmail.com'.lower(),
        'password': 'TestPassword23#'
    }
