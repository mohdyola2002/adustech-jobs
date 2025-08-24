from django.core.management.base import BaseCommand
from django.contrib.auth.models import User

class Command(BaseCommand):
    help = 'Create demo users for testing'

    def handle(self, *args, **options):
        # Create admin user
        if not User.objects.filter(username='admin').exists():
            admin_user = User.objects.create_user(
                username='admin',
                email='admin@adustech.edu.ng',
                password='admin123',
                first_name='Admin',
                last_name='User',
                is_staff=True,
                is_superuser=True
            )
            self.stdout.write(
                self.style.SUCCESS('Successfully created admin user: admin / admin123')
            )
        else:
            self.stdout.write('Admin user already exists')

        # Create student user
        if not User.objects.filter(username='student').exists():
            student_user = User.objects.create_user(
                username='student',
                email='student@adustech.edu.ng',
                password='password123',
                first_name='John',
                last_name='Doe'
            )
            self.stdout.write(
                self.style.SUCCESS('Successfully created student user: student / password123')
            )
        else:
            self.stdout.write('Student user already exists')

        self.stdout.write(
            self.style.SUCCESS('Demo users are ready for testing!')
        )