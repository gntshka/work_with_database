import csv
from email.mime import image
from slugify import slugify # нужна для слага

from django.core.management.base import BaseCommand
from phones.models import Phone


print('')
class Command(BaseCommand):
    def add_arguments(self, parser):
        pass

    def handle(self, *args, **options):
        with open('phones.csv', 'r') as file:
            phones = list(csv.DictReader(file, delimiter=';'))

        for phone in phones:
            phone_model = Phone(
                
                name = phone['name'],
                price = phone['price'],
                image = phone['image'],
                release_date = phone['release_date'],
                lte_exists = phone['lte_exists'],
                slug = slugify(phone['name']),
                
            )
            
            phone_model.save()

