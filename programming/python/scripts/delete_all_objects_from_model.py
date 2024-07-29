from django.core.management.base import BaseCommand
from tubewell.models.model import Contact


class Command(BaseCommand):
    help = 'Delete all objects from TubewellModel'

    def handle(self, *args, **options):
        Contact.objects.all().delete()
        self.stdout.write(
            self.style.SUCCESS(
                'Successfully deleted all objects from Contact.'
            )
        )
