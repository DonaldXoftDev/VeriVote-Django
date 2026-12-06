from django.conf import settings
from django.core.management import CommandError
from django.core.management.base import BaseCommand

from verivote.models import User


class Command(BaseCommand):
    help = 'Seed the initial Super-Admin user from environment variables.'

    def handle(self, *args, **options):
        email = settings.ADMIN_EMAIL.lower().strip()
        if not email:
            raise CommandError('Admin email was not provided.')

        if '@' not in email:
            raise CommandError('Admin email must have an @ symbol ')

        if not settings.ADMIN_PASSWORD:
            raise CommandError("Admin Password was not provided")

        existing = User.objects.filter(email=email).exists()
        if existing:
            self.stdout.write(self.style.WARNING('Admin with this email already exists'))
            return

        user = User.objects.create_superuser(email=email, password=settings.ADMIN_PASSWORD)
        self.stdout.write(self.style.SUCCESS(f'Seeded Admin: {user.email}'))

