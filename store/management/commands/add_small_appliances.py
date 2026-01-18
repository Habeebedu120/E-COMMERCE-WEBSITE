from django.core.management.base import BaseCommand
from django.utils.text import slugify
from store.models import Category, Product


class Command(BaseCommand):
    help = 'Adds small appliances and fans products from fouanistore.com'

    def handle(self, *args, **options):
        # Get the Small Appliances/Fans category
        try:
            category = Category.objects.get(slug='small-appliances-fans')
        except Category.DoesNotExist:
            self.stdout.write(
                self.style.ERROR('❌ Small Appliances/Fans category not found. Please run: python manage.py add_categories')
            )
            return

        # Small appliances and fans products from fouanistore.com
        small_appliances = [
            {
                'name': 'Maxi Standing Fan 20 inch White (50-12P)',
                'slug': 'maxi-standing-fan-20-inch-white-50-12p',
                'description': '''Maxi Standing Fan 20 inch White. Features:
- Model: 50-12P
- 20 inch blade size
- White color
- Adjustable height
- Oscillating function
- Multiple speed settings
- Energy efficient
- Quiet operation
- Easy to assemble
- Perfect for home and office use''',
                'price': 35000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 263,
                'featured': False,
            },
            {
                'name': 'Maxi Standing Fan 16 inch Black (40-19MR)',
                'slug': 'maxi-standing-fan-16-inch-black-40-19mr',
                'description': '''Maxi Standing Fan 16 inch Black. Features:
- Model: 40-19MR
- 16 inch blade size
- Black color
- Adjustable height
- Oscillating feature
- Multiple speed options
- Energy efficient operation
- Quiet performance
- Compact design
- Ideal for bedrooms and small spaces''',
                'price': 28000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 258,
                'featured': False,
            },
            {
                'name': 'Hisense Ice Maker 12KG/24h 1000mL water tank (ICM1263)',
                'slug': 'hisense-ice-maker-12kg-24h-1000ml-water-tank-icm1263',
                'description': '''Hisense Ice Maker 12KG/24h. Features:
- Model: ICM1263
- 12KG ice production per 24 hours
- 1000mL water tank capacity
- Compact countertop design
- Quick ice making
- Easy to use
- Energy efficient
- Perfect for home and office
- Modern design
- Reliable performance''',
                'price': 120000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 330,
                'featured': False,
            },
            {
                'name': 'Hisense Air Fryer 8L 2700W Dual Basket (H08BK2S1)',
                'slug': 'hisense-air-fryer-8l-2700w-dual-basket-h08bk2s1',
                'description': '''Hisense Air Fryer 8L 2700W Dual Basket. Features:
- Model: H08BK2S1
- 8L capacity
- 2700W power
- Dual basket design
- Healthy cooking with less oil
- Multiple cooking functions
- Digital display
- Easy to clean
- Non-stick baskets
- Perfect for families
- Quick and efficient cooking''',
                'price': 180000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 0,  # Sold Out
                'featured': False,
            },
            {
                'name': 'Maxi UPS 1.2KVA LED Version',
                'slug': 'maxi-ups-1-2kva-led-version',
                'description': '''Maxi UPS 1.2KVA LED Version. Features:
- 1.2KVA capacity
- LED display version
- Uninterruptible power supply
- Battery backup
- Surge protection
- Automatic voltage regulation
- Multiple outlets
- Perfect for computers and electronics
- Reliable power protection
- Easy to use''',
                'price': 45000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 703,
                'featured': False,
            },
            {
                'name': 'Maxi UPS 800VA LED Version',
                'slug': 'maxi-ups-800va-led-version',
                'description': '''Maxi UPS 800VA LED Version. Features:
- 800VA capacity
- LED display
- Uninterruptible power supply
- Battery backup system
- Surge protection
- Voltage regulation
- Multiple power outlets
- Compact design
- Perfect for small devices
- Reliable performance''',
                'price': 35000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 706,
                'featured': False,
            },
            {
                'name': 'Maxi Air Purifier 22 Watts Hepa Filter',
                'slug': 'maxi-air-purifier-22-watts-hepa-filter',
                'description': '''Maxi Air Purifier 22 Watts HEPA Filter. Features:
- 22 watts power consumption
- HEPA filter technology
- Air purification system
- Removes allergens and pollutants
- Quiet operation
- Multiple speed settings
- Energy efficient
- Compact design
- Perfect for bedrooms and offices
- Improves air quality''',
                'price': 55000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 300,
                'featured': False,
            },
            {
                'name': 'Maxi Coffee Maker 1500 W Black (D1501W1)',
                'slug': 'maxi-coffee-maker-1500-w-black-d1501w1',
                'description': '''Maxi Coffee Maker 1500W Black. Features:
- Model: D1501W1
- 1500W power
- Black color
- Drip coffee maker
- Programmable timer
- Auto shut-off
- Glass carafe
- Reusable filter
- Easy to clean
- Perfect for daily coffee brewing
- Reliable performance''',
                'price': 25000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 257,
                'featured': False,
            },
            {
                'name': 'Maxi Food Processor 1.5L 800W (MJ-FP60D1)',
                'slug': 'maxi-food-processor-1-5l-800w-mj-fp60d1',
                'description': '''Maxi Food Processor 1.5L 800W. Features:
- Model: MJ-FP60D1
- 1.5L capacity
- 800W power
- Multiple attachments
- Chopping, slicing, and mixing functions
- Easy to use
- Easy to clean
- Compact design
- Perfect for food preparation
- Durable construction''',
                'price': 40000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 265,
                'featured': False,
            },
            {
                'name': 'Maxi Hand Blender/Mixer 1200W (MJ-BH1201W)',
                'slug': 'maxi-hand-blender-mixer-1200w-mj-bh1201w',
                'description': '''Maxi Hand Blender/Mixer 1200W. Features:
- Model: MJ-BH1201W
- 1200W power
- Hand blender and mixer
- Multiple speed settings
- Easy to use
- Easy to clean
- Compact design
- Perfect for smoothies and soups
- Durable construction
- Versatile kitchen tool''',
                'price': 35000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 681,
                'featured': False,
            },
            {
                'name': 'Hisense Air Fryer 5.2L 1500W (H06AFGY1S1)',
                'slug': 'hisense-air-fryer-5-2l-1500w-h06afgy1s1',
                'description': '''Hisense Air Fryer 5.2L 1500W. Features:
- Model: H06AFGY1S1
- 5.2L capacity
- 1500W power
- Healthy cooking with less oil
- Digital display
- Multiple cooking functions
- Non-stick basket
- Easy to clean
- Compact design
- Perfect for small to medium families
- Quick cooking time''',
                'price': 120000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 622,
                'featured': False,
            },
            {
                'name': 'Maxi Kettle 1.7L White 2000W (SH17M301BA2)',
                'slug': 'maxi-kettle-1-7l-white-2000w-sh17m301ba2',
                'description': '''Maxi Kettle 1.7L White 2000W. Features:
- Model: SH17M301BA2
- 1.7L capacity
- 2000W power
- White color
- Fast boiling
- Auto shut-off
- Water level indicator
- Easy to use
- Easy to clean
- Perfect for daily use
- Safe operation''',
                'price': 15000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 250,
                'featured': False,
            },
            {
                'name': 'Maxi Kettle 1.7L Silver 2000W (17S30A2)',
                'slug': 'maxi-kettle-1-7l-silver-2000w-17s30a2',
                'description': '''Maxi Kettle 1.7L Silver 2000W. Features:
- Model: 17S30A2
- 1.7L capacity
- 2000W power
- Silver color
- Quick boiling
- Auto shut-off feature
- Water level indicator
- Easy to use
- Easy to clean
- Modern design
- Reliable performance''',
                'price': 15000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 252,
                'featured': False,
            },
            {
                'name': 'Maxi Pressure Cooker 6 L 1000 Watts (CS6005W)',
                'slug': 'maxi-pressure-cooker-6-l-1000-watts-cs6005w',
                'description': '''Maxi Pressure Cooker 6L 1000W. Features:
- Model: CS6005W
- 6L capacity
- 1000W power
- Electric pressure cooker
- Fast cooking
- Multiple safety features
- Easy to use
- Easy to clean
- Perfect for cooking meals quickly
- Energy efficient
- Durable construction''',
                'price': 45000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 0,  # Sold Out
                'featured': False,
            },
            {
                'name': 'Maxi Hand Mixer 300W Black (HM0293)',
                'slug': 'maxi-hand-mixer-300w-black-hm0293',
                'description': '''Maxi Hand Mixer 300W Black. Features:
- Model: HM0293
- 300W power
- Black color
- Hand mixer design
- Multiple speed settings
- Lightweight and portable
- Easy to use
- Easy to clean
- Perfect for mixing and whipping
- Compact storage
- Affordable price''',
                'price': 18000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 0,  # Sold Out
                'featured': False,
            },
        ]

        created_count = 0
        updated_count = 0

        for product_data in small_appliances:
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
                f'\n✅ Successfully processed small appliances and fans products!\n'
                f'   Created: {created_count}\n'
                f'   Updated: {updated_count}\n'
                f'   Total small appliances/fans products: {Product.objects.filter(category=category).count()}'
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



