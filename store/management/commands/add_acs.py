from django.core.management.base import BaseCommand
from django.utils.text import slugify
from store.models import Category, Product


class Command(BaseCommand):
    help = 'Adds AC (Air Conditioner) products from fouanistore.com'

    def handle(self, *args, **options):
        # Get the ACs category
        try:
            category = Category.objects.get(slug='acs')
        except Category.DoesNotExist:
            self.stdout.write(
                self.style.ERROR('❌ ACs category not found. Please run: python manage.py add_categories')
            )
            return

        # AC products from fouanistore.com
        ac_products = [
            {
                'name': 'LG Split AC 1.5 HP Dual Inverter with Gen-mode',
                'slug': 'lg-split-ac-1-5-hp-dual-inverter-with-gen-mode',
                'description': '''LG Split AC 1.5 HP Dual Inverter with Gen-mode. Features:
- 1.5 HP capacity
- Dual Inverter technology
- Gen-mode for energy efficiency
- Split AC design
- Fast cooling
- Energy efficient operation
- Quiet performance
- Remote control included
- Perfect for medium rooms
- Advanced cooling technology
- Reliable performance''',
                'price': 450000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 542,
                'featured': True,
            },
            {
                'name': 'Hisense Split AC 1.5 HP Inverter',
                'slug': 'hisense-split-ac-1-5-hp-inverter',
                'description': '''Hisense Split AC 1.5 HP Inverter. Features:
- 1.5 HP capacity
- Inverter technology
- Split AC design
- Energy efficient
- Fast cooling
- Quiet operation
- Remote control
- Perfect for medium rooms
- Reliable performance
- Affordable price
- Easy installation''',
                'price': 380000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 373,
                'featured': False,
            },
            {
                'name': 'LG Split AC 1.0 HP Dual Inverter with Gen-mode',
                'slug': 'lg-split-ac-1-0-hp-dual-inverter-with-gen-mode',
                'description': '''LG Split AC 1.0 HP Dual Inverter with Gen-mode. Features:
- 1.0 HP capacity
- Dual Inverter technology
- Gen-mode energy saving
- Split AC design
- Fast cooling
- Energy efficient
- Quiet performance
- Remote control
- Perfect for small rooms
- Advanced technology
- Reliable operation''',
                'price': 350000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 420,
                'featured': False,
            },
            {
                'name': 'LG Split AC 2.0 HP Dual Inverter',
                'slug': 'lg-split-ac-2-0-hp-dual-inverter',
                'description': '''LG Split AC 2.0 HP Dual Inverter. Features:
- 2.0 HP capacity
- Dual Inverter technology
- Split AC design
- Fast cooling
- Energy efficient operation
- Quiet performance
- Remote control included
- Perfect for large rooms
- Advanced cooling system
- Reliable and durable''',
                'price': 550000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 380,
                'featured': False,
            },
            {
                'name': 'LG Floor Standing AC 2.0 HP Inverter',
                'slug': 'lg-floor-standing-ac-2-0-hp-inverter',
                'description': '''LG Floor Standing AC 2.0 HP Inverter. Features:
- 2.0 HP capacity
- Floor standing design
- Inverter technology
- Fast cooling
- Energy efficient
- Easy installation
- Remote control
- Perfect for large spaces
- No wall mounting required
- Portable design
- Reliable performance''',
                'price': 480000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 350,
                'featured': False,
            },
            {
                'name': 'LG Floor Standing AC 2.5 HP Dual Inverter AirTower M',
                'slug': 'lg-floor-standing-ac-2-5-hp-dual-inverter-airtower-m',
                'description': '''LG Floor Standing AC 2.5 HP Dual Inverter AirTower M. Features:
- 2.5 HP capacity
- Floor standing AirTower M design
- Dual Inverter technology
- Fast and powerful cooling
- Energy efficient
- Smart features
- Remote control
- Perfect for very large rooms
- Advanced cooling technology
- Easy installation
- Premium performance''',
                'price': 650000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 280,
                'featured': True,
            },
            {
                'name': 'LG Floor Standing AC 3.0 HP Inverter',
                'slug': 'lg-floor-standing-ac-3-0-hp-inverter',
                'description': '''LG Floor Standing AC 3.0 HP Inverter. Features:
- 3.0 HP capacity
- Floor standing design
- Inverter technology
- Powerful cooling
- Energy efficient
- Large room coverage
- Remote control
- Perfect for commercial spaces
- No installation required
- Portable design
- High performance''',
                'price': 750000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 200,
                'featured': True,
            },
            {
                'name': 'LG Floor Standing AC 2.0 HP Dual Inverter Smart ThinQ Smart Care',
                'slug': 'lg-floor-standing-ac-2-0-hp-dual-inverter-smart-thinq-smart-care',
                'description': '''LG Floor Standing AC 2.0 HP Dual Inverter Smart ThinQ Smart Care. Features:
- 2.0 HP capacity
- Floor standing design
- Dual Inverter technology
- Smart ThinQ connectivity
- Smart Care features
- Wi-Fi enabled
- App control
- Remote control
- Perfect for smart homes
- Advanced features
- Energy efficient''',
                'price': 580000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 250,
                'featured': True,
            },
            {
                'name': 'Hisense Floor Standing AC 2.0 HP Normal',
                'slug': 'hisense-floor-standing-ac-2-0-hp-normal',
                'description': '''Hisense Floor Standing AC 2.0 HP Normal. Features:
- 2.0 HP capacity
- Floor standing design
- Normal (non-inverter) technology
- Fast cooling
- Easy installation
- Remote control
- Perfect for large rooms
- No wall mounting needed
- Affordable price
- Reliable performance
- Portable design''',
                'price': 420000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 432,
                'featured': False,
            },
            {
                'name': 'Hisense Split AC 1.0 HP Inverter',
                'slug': 'hisense-split-ac-1-0-hp-inverter',
                'description': '''Hisense Split AC 1.0 HP Inverter. Features:
- 1.0 HP capacity
- Inverter technology
- Split AC design
- Energy efficient
- Fast cooling
- Quiet operation
- Remote control
- Perfect for small rooms
- Affordable price
- Easy installation
- Reliable performance''',
                'price': 320000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 450,
                'featured': False,
            },
            {
                'name': 'Hisense Split AC 2.0 HP Inverter',
                'slug': 'hisense-split-ac-2-0-hp-inverter',
                'description': '''Hisense Split AC 2.0 HP Inverter. Features:
- 2.0 HP capacity
- Inverter technology
- Split AC design
- Energy efficient operation
- Fast cooling
- Quiet performance
- Remote control
- Perfect for large rooms
- Reliable cooling
- Easy installation
- Great value for money''',
                'price': 480000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 320,
                'featured': False,
            },
            {
                'name': 'LG Split AC Installation Kit',
                'slug': 'lg-split-ac-installation-kit',
                'description': '''LG Split AC Installation Kit. Features:
- Complete installation kit
- For LG Split AC units
- Includes all necessary components
- Copper pipes
- Drainage pipes
- Installation accessories
- Professional quality
- Easy installation
- Compatible with LG ACs
- Perfect for new installations
- All-in-one kit''',
                'price': 25000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 500,
                'featured': False,
            },
        ]

        created_count = 0
        updated_count = 0

        for product_data in ac_products:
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
                status = "✓ Created" if product_data['stock'] > 0 else "✓ Created (Sold Out)"
                self.stdout.write(
                    self.style.SUCCESS(f'{status}: {product.name}')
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
                f'\n✅ Successfully processed AC products!\n'
                f'   Created: {created_count}\n'
                f'   Updated: {updated_count}\n'
                f'   Total AC products: {Product.objects.filter(category=category).count()}'
            )
        )
        self.stdout.write(
            self.style.WARNING(
                '\n⚠️  Note: Product images need to be added manually through the admin panel.\n'
                '   Go to Admin → Store → Products to upload images for each product.'
            )
        )
        self.stdout.write(
            self.style.NOTICE(
                '\n💡 Tip: Prices are placeholder values. Update them in the admin panel\n'
                '   to match the exact prices from fouanistore.com'
            )
        )



