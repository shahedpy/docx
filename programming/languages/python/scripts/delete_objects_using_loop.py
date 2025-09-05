from django.core.management.base import BaseCommand
from tubewell.models.model import TubewellModel


class Command(BaseCommand):
    help = 'Delete objects from TubewellModel using a loop'

    def handle(self, *args, **options):
        tubewell_objects = TubewellModel.objects.all()[:50000]

        for obj in tubewell_objects:
            oid = obj.id
            obj.delete()
            self.stdout.write(self.style.SUCCESS(f'Successfully deleted object with id {oid} from TubewellModel.'))

        self.stdout.write(self.style.SUCCESS('All objects deleted from TubewellModel using a loop.'))
