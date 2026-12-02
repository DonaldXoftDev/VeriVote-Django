import pytest
from django.test import Client
from django.urls import reverse


@pytest.mark.parametrize(
    'url_name', [
        'home',
        'register',
        'login',
        'organizer-lobby',
        'organizer-dashboard',
    ]
)
def test_sprint0_pages_returns_200(client: Client, url_name:str):
    response = client.get(reverse(url_name))
    assert response.status_code == 200

