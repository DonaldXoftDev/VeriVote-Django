from django.core.management import CommandError
from django.core.management.base import BaseCommand

from config.settings import ADMIN_EMAIL, ADMIN_PASSWORD
from verivote.models import User


class Command(BaseCommand):
    help = 'Seed the initial Super-Admin user from environment variables.'

    def handle(self, *args, **options):
        email = ADMIN_EMAIL.lower().strip()
        if not email:
            raise CommandError('Admin email was not provided.')

        if '@' not in email:
            raise CommandError('Admin email must have an @ symbol ')

        if not ADMIN_PASSWORD:
            raise CommandError("Admin Password was not provided")

        existing = User.objects.filter(email=email).exists()
        if existing:
            self.stdout.write(self.style.WARNING('Admin with this email already exists'))
            return

        user = User.objects.create_superuser(email=email, password=ADMIN_PASSWORD)
        self.stdout.write(self.style.SUCCESS(f'Seeded Admin: {user.email}'))

