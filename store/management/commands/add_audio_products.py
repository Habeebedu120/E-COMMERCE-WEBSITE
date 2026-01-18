from django.core.management.base import BaseCommand
from django.utils.text import slugify
from store.models import Category, Product


class Command(BaseCommand):
    help = 'Adds audio products from fouanistore.com'

    def handle(self, *args, **options):
        # Get the Audio category
        try:
            category = Category.objects.get(slug='audio')
        except Category.DoesNotExist:
            self.stdout.write(
                self.style.ERROR('❌ Audio category not found. Please run: python manage.py add_categories')
            )
            return

        # Audio products from fouanistore.com
        audio_products = [
            {
                'name': 'LG Home Theater System 1000W 4.2CH (LHD675)',
                'slug': 'lg-home-theater-system-1000w-4-2ch-lhd675',
                'description': '''LG Home Theater System 1000W 4.2CH. Features:
- Model: LHD675
- 1000W total power output
- 4.2 channel surround sound
- Bluetooth connectivity
- USB and AUX input
- Multiple audio formats support
- Wireless subwoofer
- HDMI connectivity
- Perfect for home entertainment
- Immersive sound experience
- Easy setup and installation''',
                'price': 475000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 475,
                'featured': True,
            },
            {
                'name': 'Hisense Micro Hi-Fi System 50W (HA120)',
                'slug': 'hisense-micro-hi-fi-system-50w-ha120',
                'description': '''Hisense Micro Hi-Fi System 50W. Features:
- Model: HA120
- 50W power output
- Compact micro hi-fi system
- CD player
- USB and AUX input
- Bluetooth connectivity
- FM radio
- Remote control included
- Perfect for small spaces
- Clear and crisp sound
- Affordable audio solution''',
                'price': 65000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 261,
                'featured': False,
            },
            {
                'name': 'LG XBOOM Party Speaker 300W (RNC5)',
                'slug': 'lg-xboom-party-speaker-300w-rnc5',
                'description': '''LG XBOOM Party Speaker 300W. Features:
- Model: RNC5
- 300W powerful sound
- Party speaker design
- Bluetooth connectivity
- USB and AUX input
- LED light effects
- Long battery life
- Portable design
- Perfect for parties and events
- Powerful bass
- Wireless connectivity''',
                'price': 180000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 150,
                'featured': False,
            },
            {
                'name': 'LG XBOOM Party Speaker 450W (RNC7)',
                'slug': 'lg-xboom-party-speaker-450w-rnc7',
                'description': '''LG XBOOM Party Speaker 450W. Features:
- Model: RNC7
- 450W powerful output
- Party speaker system
- Bluetooth wireless
- USB and AUX connectivity
- LED party lights
- Extended battery life
- Portable and rechargeable
- Perfect for large parties
- Enhanced bass performance
- Professional sound quality''',
                'price': 250000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 120,
                'featured': False,
            },
            {
                'name': 'LG XBOOM Party Speaker 800W (RNC9)',
                'slug': 'lg-xboom-party-speaker-800w-rnc9',
                'description': '''LG XBOOM Party Speaker 800W. Features:
- Model: RNC9
- 800W maximum power
- Professional party speaker
- Bluetooth connectivity
- USB and AUX input
- Advanced LED lighting effects
- Long-lasting battery
- Portable design
- Perfect for large events
- Powerful bass and clear highs
- Professional-grade sound''',
                'price': 400000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 80,
                'featured': True,
            },
            {
                'name': 'LG Portable Bluetooth Speaker XBOOM Go (XG2)',
                'slug': 'lg-portable-bluetooth-speaker-xboom-go-xg2',
                'description': '''LG Portable Bluetooth Speaker XBOOM Go. Features:
- Model: XG2
- Portable design
- Bluetooth connectivity
- Compact and lightweight
- Long battery life
- Water resistant
- Clear sound quality
- Easy to carry
- Perfect for outdoor use
- Affordable portable speaker
- USB charging''',
                'price': 35000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 200,
                'featured': False,
            },
            {
                'name': 'LG Portable Bluetooth Speaker 10W XBOOM Grab',
                'slug': 'lg-portable-bluetooth-speaker-10w-xboom-grab',
                'description': '''LG Portable Bluetooth Speaker 10W XBOOM Grab. Features:
- 10W power output
- Portable Bluetooth speaker
- Compact grab design
- Wireless connectivity
- Long battery life
- Water resistant
- Easy to carry
- Perfect for on-the-go
- Clear audio quality
- USB charging port
- Affordable price''',
                'price': 25000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 180,
                'featured': False,
            },
            {
                'name': 'LG Soundbar with Subwoofer 340W',
                'slug': 'lg-soundbar-with-subwoofer-340w',
                'description': '''LG Soundbar with Subwoofer 340W. Features:
- 340W total power
- Soundbar with wireless subwoofer
- Bluetooth connectivity
- HDMI ARC support
- Multiple audio inputs
- Virtual surround sound
- Easy setup
- Perfect for TV audio enhancement
- Powerful bass from subwoofer
- Clear dialogue and sound effects
- Modern design''',
                'price': 180000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 100,
                'featured': False,
            },
            {
                'name': 'LG Soundbar with Subwoofer 300W (S40T)',
                'slug': 'lg-soundbar-with-subwoofer-300w-s40t',
                'description': '''LG Soundbar with Subwoofer 300W. Features:
- Model: S40T
- 300W power output
- Soundbar with wireless subwoofer
- Bluetooth connectivity
- HDMI connectivity
- Multiple input options
- Virtual surround sound
- Easy installation
- Perfect for home theater
- Enhanced TV audio
- Compact design''',
                'price': 150000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 120,
                'featured': False,
            },
            {
                'name': 'LG Soundbar with Subwoofer 400W',
                'slug': 'lg-soundbar-with-subwoofer-400w',
                'description': '''LG Soundbar with Subwoofer 400W. Features:
- 400W total power
- Soundbar with wireless subwoofer
- Bluetooth wireless
- HDMI ARC support
- Multiple audio inputs
- Advanced sound processing
- Easy setup
- Perfect for large TVs
- Immersive audio experience
- Powerful bass performance
- Premium sound quality''',
                'price': 220000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 90,
                'featured': True,
            },
            {
                'name': 'LG Soundbar with Subwoofer 600W',
                'slug': 'lg-soundbar-with-subwoofer-600w',
                'description': '''LG Soundbar with Subwoofer 600W. Features:
- 600W powerful output
- Soundbar with wireless subwoofer
- Bluetooth connectivity
- HDMI eARC support
- Multiple connectivity options
- Premium sound processing
- Easy installation
- Perfect for premium home theater
- Immersive surround sound
- Powerful deep bass
- Professional audio quality''',
                'price': 350000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 60,
                'featured': True,
            },
            {
                'name': 'Hisense Soundbar with Subwoofer 200W',
                'slug': 'hisense-soundbar-with-subwoofer-200w',
                'description': '''Hisense Soundbar with Subwoofer 200W. Features:
- 200W power output
- Soundbar with wireless subwoofer
- Bluetooth connectivity
- HDMI connectivity
- Multiple audio inputs
- Virtual surround sound
- Easy setup
- Perfect for TV audio upgrade
- Enhanced bass performance
- Clear sound quality
- Affordable price''',
                'price': 120000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 150,
                'featured': False,
            },
        ]

        created_count = 0
        updated_count = 0

        for product_data in audio_products:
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
                f'\n✅ Successfully processed audio products!\n'
                f'   Created: {created_count}\n'
                f'   Updated: {updated_count}\n'
                f'   Total audio products: {Product.objects.filter(category=category).count()}'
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



