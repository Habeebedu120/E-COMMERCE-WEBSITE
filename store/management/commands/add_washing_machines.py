from django.core.management.base import BaseCommand
from django.utils.text import slugify
from store.models import Category, Product


class Command(BaseCommand):
    help = 'Adds washing machine products from fouanistore.com'

    def handle(self, *args, **options):
        # Get the Washing Machines category
        try:
            category = Category.objects.get(slug='washing-machines')
        except Category.DoesNotExist:
            self.stdout.write(
                self.style.ERROR('❌ Washing Machines category not found. Please run: python manage.py add_categories')
            )
            return

        # Washing machine products from fouanistore.com
        washing_machines = [
            {
                'name': 'LG Top Load Twin Tub 7KG (P861RONT) Washing Machine',
                'slug': 'lg-top-load-twin-tub-7kg-p861ront-washing-machine',
                'description': '''LG Top Load Twin Tub Washing Machine with 7KG capacity. Features:
- Twin tub design for washing and spinning
- Model: P861RONT
- Energy efficient operation
- Durable construction
- Easy to use controls
- Perfect for small to medium families''',
                'price': 150000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 751,
                'featured': False,
            },
            {
                'name': 'Hisense Top Load 11KG (WSRB113) Washing Machine',
                'slug': 'hisense-top-load-11kg-wsrb113-washing-machine',
                'description': '''Hisense Top Load Washing Machine with 11KG capacity. Features:
- Large 11KG capacity for big families
- Model: WSRB113
- Top load design for easy access
- Multiple wash programs
- Energy efficient
- Durable and reliable performance''',
                'price': 180000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 68,
                'featured': False,
            },
            {
                'name': 'LG Front Load 10.5KG (F4V3RYP6JE) Washing Machine',
                'slug': 'lg-front-load-10-5kg-f4v3ryp6je-washing-machine',
                'description': '''LG Front Load Washing Machine with 10.5KG capacity. Features:
- Front load design for space efficiency
- Model: F4V3RYP6JE
- 10.5KG large capacity
- Advanced washing technology
- Multiple wash programs
- Energy and water efficient
- Quiet operation
- Perfect for modern homes''',
                'price': 350000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 43,
                'featured': True,
            },
            {
                'name': 'Hisense Front Load 8KG (WFQP8014T) Washing Machine',
                'slug': 'hisense-front-load-8kg-wfqp8014t-washing-machine',
                'description': '''Hisense Front Load Washing Machine with 8KG capacity. Features:
- Front load design
- Model: WFQP8014T
- 8KG capacity suitable for medium families
- Multiple wash programs
- Energy efficient operation
- Compact design saves space
- Reliable performance
- Easy to use controls''',
                'price': 250000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 46,
                'featured': False,
            },
        ]

        created_count = 0
        updated_count = 0

        for product_data in washing_machines:
            # Generate slug if not provided
            if not product_data.get('slug'):
                product_data['slug'] = slugify(product_data['name'])

            product, created = Product.objects.get_or_create(
                slug=product_data['slug'],
                defaults={
                    'category': category,
                    'name': product_data['name'],
                    'description': product_data['description'],
                    'price': product_data['price'],
                    'discount_price': product_data.get('discount_price'),
                    'stock': product_data['stock'],
                    'available': product_data['stock'] > 0,
                    'featured': product_data.get('featured', False),
                }
            )

            if created:
                created_count += 1
                self.stdout.write(
                    self.style.SUCCESS(f'✓ Created: {product.name}')
                )
            else:
                # Update existing product
                product.category = category
                product.name = product_data['name']
                product.description = product_data['description']
                product.price = product_data['price']
                product.discount_price = product_data.get('discount_price')
                product.stock = product_data['stock']
                product.available = product_data['stock'] > 0
                product.featured = product_data.get('featured', False)
                product.save()
                updated_count += 1
                self.stdout.write(
                    self.style.WARNING(f'↻ Updated: {product.name}')
                )

        self.stdout.write(
            self.style.SUCCESS(
                f'\n✅ Successfully processed washing machines!\n'
                f'   Created: {created_count}\n'
                f'   Updated: {updated_count}\n'
                f'   Total washing machines: {Product.objects.filter(category=category).count()}'
            )
        )
        self.stdout.write(
            self.style.WARNING(
                '\n⚠️  Note: Product images need to be added manually through the admin panel.\n'
                '   Go to Admin → Store → Products to upload images for each product.'
            )
        )



