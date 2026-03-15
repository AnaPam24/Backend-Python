from django.core.management.base import BaseCommand
from django.core import management


class Command(BaseCommand):
    """

    """
    def handle(self, *args, **options):
        management.call_command('loaddata', 'user_type', verbosity=0)
        management.call_command('loaddata', 'user_configuration', verbosity=0)
        management.call_command('loaddata', 'user_profile', verbosity=0)

        self.stdout.write(self.style.SUCCESS('All fixtures imported succesfully!'))
