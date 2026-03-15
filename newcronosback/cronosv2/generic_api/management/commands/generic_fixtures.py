from django.core.management.base import BaseCommand, CommandError
from django.core.management.commands import loaddata
from django.core import management


class Command(BaseCommand):

    def handle(self, *args, **options):
        management.call_command('loaddata', 'country', verbosity=0)
        management.call_command('loaddata', 'state', verbosity=0)
        management.call_command('loaddata', 'city', verbosity=0)
        management.call_command('loaddata', 'currency', verbosity=0)
        management.call_command('loaddata', 'language', verbosity=0)
        management.call_command('loaddata', 'line', verbosity=0)
        management.call_command('loaddata', 'road_type', verbosity=0)
        management.call_command('loaddata', 'unit', verbosity=0)
        # TODO: Check this items fixtures :(
        management.call_command('loaddata', 'product_category', verbosity=0)
        management.call_command('loaddata', 'product', verbosity=0)

        self.stdout.write(self.style.SUCCESS('All fixtures imported succesfully!'))
