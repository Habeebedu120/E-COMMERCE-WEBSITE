from django.core.management.base import BaseCommand
from django.utils.text import slugify
from store.models import Category, Product


class Command(BaseCommand):
    help = 'Adds furniture products from fouanistore.com'

    def handle(self, *args, **options):
        # Get the Furnitures category
        try:
            category = Category.objects.get(slug='furnitures')
        except Category.DoesNotExist:
            self.stdout.write(
                self.style.ERROR('❌ Furnitures category not found. Please run: python manage.py add_categories')
            )
            return

        # Furniture products from fouanistore.com
        furniture_products = [
            {
                'name': 'Maxi Paladio TV Stand 136CM (Off White)',
                'slug': 'maxi-paladio-tv-stand-136cm-off-white',
                'description': '''Maxi Paladio TV Stand 136CM Off White. Features:
- 136CM width
- Off white color
- Modern Paladio design
- Sturdy construction
- Multiple shelves for storage
- Perfect for TVs up to 65 inches
- Cable management system
- Easy to assemble
- Durable materials
- Perfect for living rooms
- Contemporary style''',
                'price': 85000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 662,
                'featured': False,
            },
            {
                'name': 'Maxi TV Stand 120CM (Black)',
                'slug': 'maxi-tv-stand-120cm-black',
                'description': '''Maxi TV Stand 120CM Black. Features:
- 120CM width
- Black color
- Modern design
- Sturdy construction
- Multiple storage shelves
- Perfect for TVs up to 55 inches
- Cable management
- Easy assembly
- Durable build
- Perfect for bedrooms and living rooms
- Affordable price''',
                'price': 65000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 450,
                'featured': False,
            },
            {
                'name': 'Maxi TV Stand 150CM (Brown)',
                'slug': 'maxi-tv-stand-150cm-brown',
                'description': '''Maxi TV Stand 150CM Brown. Features:
- 150CM width
- Brown wood finish
- Classic design
- Sturdy construction
- Multiple storage compartments
- Perfect for large TVs up to 75 inches
- Cable management system
- Easy to assemble
- Durable materials
- Perfect for large living rooms
- Traditional style''',
                'price': 120000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 380,
                'featured': True,
            },
            {
                'name': 'Maxi Entertainment Center 180CM (White)',
                'slug': 'maxi-entertainment-center-180cm-white',
                'description': '''Maxi Entertainment Center 180CM White. Features:
- 180CM width
- White color
- Large entertainment center
- Multiple shelves and compartments
- Perfect for large TVs and audio systems
- Cable management
- Storage for media devices
- Easy assembly
- Modern design
- Perfect for home theaters
- Spacious storage''',
                'price': 150000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 280,
                'featured': True,
            },
            {
                'name': 'Maxi TV Stand with Glass Doors 140CM (Black)',
                'slug': 'maxi-tv-stand-with-glass-doors-140cm-black',
                'description': '''Maxi TV Stand with Glass Doors 140CM Black. Features:
- 140CM width
- Black finish
- Glass doors for display
- Modern design
- Multiple storage shelves
- Perfect for TVs up to 65 inches
- Glass door compartments
- Cable management
- Easy to clean
- Perfect for living rooms
- Elegant appearance''',
                'price': 95000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 320,
                'featured': False,
            },
            {
                'name': 'Maxi Corner TV Stand (Brown)',
                'slug': 'maxi-corner-tv-stand-brown',
                'description': '''Maxi Corner TV Stand Brown. Features:
- Corner design
- Brown wood finish
- Space-saving design
- Perfect for corner placement
- Multiple storage shelves
- Suitable for TVs up to 55 inches
- Cable management
- Easy assembly
- Durable construction
- Perfect for small spaces
- Efficient use of space''',
                'price': 75000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 200,
                'featured': False,
            },
            {
                'name': 'Maxi Floating TV Stand 100CM (White)',
                'slug': 'maxi-floating-tv-stand-100cm-white',
                'description': '''Maxi Floating TV Stand 100CM White. Features:
- 100CM width
- White color
- Floating/wall-mounted design
- Modern minimalist style
- Space-saving
- Perfect for wall mounting
- Clean look
- Easy installation
- Perfect for modern homes
- Minimalist design
- Contemporary style''',
                'price': 55000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 180,
                'featured': False,
            },
            {
                'name': 'Maxi TV Stand with Drawers 130CM (Oak)',
                'slug': 'maxi-tv-stand-with-drawers-130cm-oak',
                'description': '''Maxi TV Stand with Drawers 130CM Oak. Features:
- 130CM width
- Oak wood finish
- Drawer storage
- Classic design
- Multiple drawers
- Perfect for TVs up to 60 inches
- Additional storage space
- Cable management
- Easy assembly
- Perfect for organized storage
- Traditional style''',
                'price': 110000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 250,
                'featured': False,
            },
            {
                'name': 'Maxi Low Profile TV Stand 110CM (Grey)',
                'slug': 'maxi-low-profile-tv-stand-110cm-grey',
                'description': '''Maxi Low Profile TV Stand 110CM Grey. Features:
- 110CM width
- Grey color
- Low profile design
- Modern style
- Minimal height
- Perfect for wall-mounted TVs
- Storage shelf
- Cable management
- Easy assembly
- Perfect for modern interiors
- Sleek design''',
                'price': 70000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 300,
                'featured': False,
            },
            {
                'name': 'Maxi TV Stand with LED Lights 145CM (Black)',
                'slug': 'maxi-tv-stand-with-led-lights-145cm-black',
                'description': '''Maxi TV Stand with LED Lights 145CM Black. Features:
- 145CM width
- Black finish
- Built-in LED lights
- Modern design
- Ambient lighting
- Perfect for TVs up to 70 inches
- Multiple storage shelves
- LED light effects
- Cable management
- Perfect for entertainment rooms
- Eye-catching design''',
                'price': 130000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 150,
                'featured': True,
            },
        ]

        created_count = 0
        updated_count = 0

        for product_data in furniture_products:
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
                f'\n✅ Successfully processed furniture products!\n'
                f'   Created: {created_count}\n'
                f'   Updated: {updated_count}\n'
                f'   Total furniture products: {Product.objects.filter(category=category).count()}'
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



