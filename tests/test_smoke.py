def test_django_settings_load() -> None:
    from django.conf import settings
    assert "verivote" in settings.INSTALLED_APPS
