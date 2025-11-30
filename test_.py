import csv
from slugify import slugify

class Phone:
    def __init__(self, name, price, image, release_date, lte_exists, slug):
        self.name = name
        self.price = price
        self.image = image
        self.realese_date = release_date
        self.lte_exists = lte_exists
        self.slug = slug



def handle():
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
            
print('')
print('')
handle()
print('')
print('')