from django.core.management.base import BaseCommand
from store.models import Category


class Command(BaseCommand):
    help = 'Adds all categories from fouanistore.com'

    def handle(self, *args, **options):
        categories_data = [
            {
                'name': 'Audio',
                'slug': 'audio',
                'description': 'Audio equipment including speakers, soundbars, and home theater systems'
            },
            {
                'name': 'Refrigerator',
                'slug': 'refrigerator',
                'description': 'Refrigerators including top freezer, side-by-side, and single door models'
            },
            {
                'name': 'Washing Machines',
                'slug': 'washing-machines',
                'description': 'Washing machines including top load, front load, and twin tub models'
            },
            {
                'name': 'TVs',
                'slug': 'tvs',
                'description': 'Televisions including OLED, QNED, NanoCell, and UHD 4K Smart TVs'
            },
            {
                'name': 'ACs',
                'slug': 'acs',
                'description': 'Air conditioners including split AC, floor standing AC, and inverter models'
            },
            {
                'name': 'Small Appliances/Fans',
                'slug': 'small-appliances-fans',
                'description': 'Small appliances including fans, air fryers, microwaves, and kitchen appliances'
            },
            {
                'name': 'Power Solution',
                'slug': 'power-solution',
                'description': 'Solar power solutions including inverters, batteries, and solar panels'
            },
            {
                'name': 'Furnitures',
                'slug': 'furnitures',
                'description': 'Furniture items including TV stands and home furniture'
            },
        ]

        created_count = 0
        updated_count = 0

        for cat_data in categories_data:
            category, created = Category.objects.get_or_create(
                slug=cat_data['slug'],
                defaults={
                    'name': cat_data['name'],
                    'description': cat_data['description']
                }
            )
            
            if created:
                created_count += 1
                self.stdout.write(
                    self.style.SUCCESS(f'✓ Created category: {category.name}')
                )
            else:
                # Update existing category if needed
                if category.name != cat_data['name'] or category.description != cat_data['description']:
                    category.name = cat_data['name']
                    category.description = cat_data['description']
                    category.save()
                    updated_count += 1
                    self.stdout.write(
                        self.style.WARNING(f'↻ Updated category: {category.name}')
                    )
                else:
                    self.stdout.write(
                        self.style.NOTICE(f'- Category already exists: {category.name}')
                    )

        self.stdout.write(
            self.style.SUCCESS(
                f'\n✅ Successfully processed categories!\n'
                f'   Created: {created_count}\n'
                f'   Updated: {updated_count}\n'
                f'   Total: {Category.objects.count()} categories'
            )
        )



