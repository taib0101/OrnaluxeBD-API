from django.core.management.base import BaseCommand, CommandError
from django.contrib.auth import get_user_model
from distlib.compat import raw_input


class Command(BaseCommand):
    help = 'Create django superuser'

    def handle(self, *args, **kwargs):
        print("Built-In Command: ")
        print("python3 manage.py createsuperuser")

        print("Custom command: ")
        print("python3 manage.py create_dj_super_user")

        username = raw_input('Username: ')
        password = raw_input('Password: ')
        confirm_password = raw_input('Confirm password: ')

        User = get_user_model()

        if password != confirm_password:
            raise CommandError("Password does not match")

        if User.objects.filter(username=username).exists():
            raise CommandError("Username already exists")

        try:
            user = User(
                username=username,
                is_staff=True,
                is_superuser=True,
                is_active=True,
            )

            user.set_password(password)
            user.save()

            self.stdout.write(
                self.style.SUCCESS(
                    f"Superuser '{username}' created successfully"
                )
            )
            return 'Django superuser created'
        except Exception as e:
            return CommandError(str(e))