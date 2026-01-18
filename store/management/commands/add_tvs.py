from django.core.management.base import BaseCommand
from django.utils.text import slugify
from store.models import Category, Product


class Command(BaseCommand):
    help = 'Adds TV products from fouanistore.com'

    def handle(self, *args, **options):
        # Get the TVs category
        try:
            category = Category.objects.get(slug='tvs')
        except Category.DoesNotExist:
            self.stdout.write(
                self.style.ERROR('❌ TVs category not found. Please run: python manage.py add_categories')
            )
            return

        # TV products from fouanistore.com
        tv_products = [
            {
                'name': 'LG TV OLED 97 Inch G5 4K Smart TV AI Magic Remote webOS25',
                'slug': 'lg-tv-oled-97-inch-g5-4k-smart-tv-ai-magic-remote-webos25',
                'description': '''LG TV OLED 97 Inch G5 4K Smart TV. Features:
- 97 inch OLED display
- 4K Ultra HD resolution
- AI Magic Remote included
- webOS25 smart platform
- Perfect black with OLED technology
- HDR10 and Dolby Vision support
- α11 AI Processor Gen7
- ThinQ AI integration
- Immersive viewing experience
- Premium picture quality
- Perfect for large home theaters''',
                'price': 30500000.00,  # NGN - from website
                'discount_price': None,
                'stock': 5,
                'featured': True,
            },
            {
                'name': 'Hisense TV 55 Inch UHD 4K Smart',
                'slug': 'hisense-tv-55-inch-uhd-4k-smart',
                'description': '''Hisense TV 55 Inch UHD 4K Smart. Features:
- 55 inch display
- 4K Ultra HD resolution
- Smart TV functionality
- HDR support
- Multiple connectivity options
- Built-in apps
- Clear and vibrant picture
- Energy efficient
- Perfect for living rooms
- Affordable 4K smart TV''',
                'price': 450000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 0,  # Sold Out
                'featured': False,
            },
            {
                'name': 'Hisense TV UHD 50 Inch A6N 4K Smart',
                'slug': 'hisense-tv-uhd-50-inch-a6n-4k-smart',
                'description': '''Hisense TV UHD 50 Inch A6N 4K Smart. Features:
- 50 inch display
- 4K Ultra HD resolution
- Model: A6N
- Smart TV platform
- HDR support
- Multiple HDMI ports
- Built-in streaming apps
- Clear picture quality
- Perfect for medium rooms
- Affordable price''',
                'price': 380000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 617,
                'featured': False,
            },
            {
                'name': 'LG TV UHD 50 Inch UT73 4K Smart TV AI Magic remote HDR10 webOS24',
                'slug': 'lg-tv-uhd-50-inch-ut73-4k-smart-tv-ai-magic-remote-hdr10-webos24',
                'description': '''LG TV UHD 50 Inch UT73 4K Smart TV. Features:
- 50 inch display
- 4K Ultra HD resolution
- Model: UT73
- AI Magic Remote included
- HDR10 support
- webOS24 smart platform
- ThinQ AI integration
- Multiple streaming apps
- Clear and vibrant picture
- Perfect for home entertainment''',
                'price': 420000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 809,
                'featured': True,
            },
            {
                'name': 'LG TV UHD 65 Inch UT73 4K Smart TV AI Magic Remote webOS24',
                'slug': 'lg-tv-uhd-65-inch-ut73-4k-smart-tv-ai-magic-remote-webos24',
                'description': '''LG TV UHD 65 Inch UT73 4K Smart TV. Features:
- 65 inch large display
- 4K Ultra HD resolution
- Model: UT73
- AI Magic Remote included
- webOS24 smart platform
- HDR10 support
- ThinQ AI features
- Multiple connectivity options
- Immersive viewing experience
- Perfect for large living rooms''',
                'price': 650000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 0,  # Sold Out
                'featured': False,
            },
            {
                'name': 'LG TV FHD 43 Inch LR600 Smart',
                'slug': 'lg-tv-fhd-43-inch-lr600-smart',
                'description': '''LG TV FHD 43 Inch LR600 Smart. Features:
- 43 inch display
- Full HD 1080p resolution
- Model: LR600
- Smart TV functionality
- webOS platform
- Multiple apps support
- Clear picture quality
- Perfect for bedrooms and small rooms
- Affordable smart TV
- Energy efficient''',
                'price': 280000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 784,
                'featured': True,
            },
            {
                'name': 'LG TV NanoCell 55 Inch NANO80 4K Smart TV AI Magic remote HDR10 webOS24',
                'slug': 'lg-tv-nanocell-55-inch-nano80-4k-smart-tv-ai-magic-remote-hdr10-webos24',
                'description': '''LG TV NanoCell 55 Inch NANO80 4K Smart TV. Features:
- 55 inch NanoCell display
- 4K Ultra HD resolution
- Model: NANO80
- AI Magic Remote included
- HDR10 support
- webOS24 smart platform
- NanoCell technology for accurate colors
- Wide viewing angles
- ThinQ AI integration
- Perfect picture quality''',
                'price': 550000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 789,
                'featured': False,
            },
            {
                'name': 'Hisense TV UHD 58 Inch A6N 4K Smart',
                'slug': 'hisense-tv-uhd-58-inch-a6n-4k-smart',
                'description': '''Hisense TV UHD 58 Inch A6N 4K Smart. Features:
- 58 inch display
- 4K Ultra HD resolution
- Model: A6N
- Smart TV platform
- HDR support
- Multiple HDMI ports
- Built-in streaming apps
- Clear and vibrant picture
- Perfect for medium to large rooms
- Great value for money''',
                'price': 480000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 721,
                'featured': False,
            },
            {
                'name': 'LG TV QNED 55 Inch QNED80T6B 4K Smart',
                'slug': 'lg-tv-qned-55-inch-qned80t6b-4k-smart',
                'description': '''LG TV QNED 55 Inch QNED80T6B 4K Smart. Features:
- 55 inch QNED display
- 4K Ultra HD resolution
- Model: QNED80T6B
- QNED technology for enhanced picture
- Smart TV with webOS
- HDR10 and Dolby Vision
- Multiple connectivity options
- Premium picture quality
- Perfect for home entertainment
- Advanced display technology''',
                'price': 750000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 763,
                'featured': True,
            },
            {
                'name': 'LG TV OLED 83 Inch C5 4K Smart',
                'slug': 'lg-tv-oled-83-inch-c5-4k-smart',
                'description': '''LG TV OLED 83 Inch C5 4K Smart. Features:
- 83 inch OLED display
- 4K Ultra HD resolution
- Model: C5
- OLED technology for perfect blacks
- Smart TV with webOS
- HDR10 and Dolby Vision
- AI processor
- Immersive viewing experience
- Premium picture quality
- Perfect for large home theaters''',
                'price': 8500000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 3,
                'featured': True,
            },
            {
                'name': 'LG TV OLED 77 Inch C5 4K Smart',
                'slug': 'lg-tv-oled-77-inch-c5-4k-smart',
                'description': '''LG TV OLED 77 Inch C5 4K Smart. Features:
- 77 inch OLED display
- 4K Ultra HD resolution
- Model: C5
- OLED perfect black technology
- Smart TV platform
- HDR10 and Dolby Vision
- AI processing
- Premium viewing experience
- Perfect for large rooms
- Exceptional picture quality''',
                'price': 6500000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 5,
                'featured': True,
            },
            {
                'name': 'LG TV OLED 65 Inch C5 4K Smart',
                'slug': 'lg-tv-oled-65-inch-c5-4k-smart',
                'description': '''LG TV OLED 65 Inch C5 4K Smart. Features:
- 65 inch OLED display
- 4K Ultra HD resolution
- Model: C5
- OLED technology
- Smart TV functionality
- HDR10 and Dolby Vision
- AI processor
- Immersive picture quality
- Perfect for living rooms
- Premium viewing experience''',
                'price': 4500000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 8,
                'featured': True,
            },
            {
                'name': 'LG TV OLED 55 Inch C4 4K Smart',
                'slug': 'lg-tv-oled-55-inch-c4-4k-smart',
                'description': '''LG TV OLED 55 Inch C4 4K Smart. Features:
- 55 inch OLED display
- 4K Ultra HD resolution
- Model: C4
- OLED perfect black
- Smart TV platform
- HDR10 and Dolby Vision
- AI features
- Premium picture quality
- Perfect for medium rooms
- Exceptional viewing experience''',
                'price': 3200000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 10,
                'featured': True,
            },
            {
                'name': 'LG TV QNED 75 Inch QNED80T6B 4K Smart',
                'slug': 'lg-tv-qned-75-inch-qned80t6b-4k-smart',
                'description': '''LG TV QNED 75 Inch QNED80T6B 4K Smart. Features:
- 75 inch QNED display
- 4K Ultra HD resolution
- Model: QNED80T6B
- QNED technology
- Smart TV with webOS
- HDR10 and Dolby Vision
- Large screen experience
- Premium picture quality
- Perfect for large living rooms
- Advanced display technology''',
                'price': 2800000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 6,
                'featured': True,
            },
            {
                'name': 'LG TV QNED 86 Inch QNED80T6B 4K Smart',
                'slug': 'lg-tv-qned-86-inch-qned80t6b-4k-smart',
                'description': '''LG TV QNED 86 Inch QNED80T6B 4K Smart. Features:
- 86 inch QNED display
- 4K Ultra HD resolution
- Model: QNED80T6B
- QNED technology for enhanced colors
- Smart TV platform
- HDR10 and Dolby Vision
- Massive screen size
- Premium viewing experience
- Perfect for home theaters
- Exceptional picture quality''',
                'price': 4500000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 4,
                'featured': True,
            },
            {
                'name': 'LG TV NanoCell 75 Inch NANO80T6A 4K Smart',
                'slug': 'lg-tv-nanocell-75-inch-nano80t6a-4k-smart',
                'description': '''LG TV NanoCell 75 Inch NANO80T6A 4K Smart. Features:
- 75 inch NanoCell display
- 4K Ultra HD resolution
- Model: NANO80T6A
- NanoCell technology
- Smart TV with webOS
- HDR10 support
- Large screen viewing
- Accurate colors
- Perfect for large rooms
- Premium picture quality''',
                'price': 1800000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 7,
                'featured': False,
            },
            {
                'name': 'LG TV NanoCell 86 Inch NANO80T6A 4K Smart',
                'slug': 'lg-tv-nanocell-86-inch-nano80t6a-4k-smart',
                'description': '''LG TV NanoCell 86 Inch NANO80T6A 4K Smart. Features:
- 86 inch NanoCell display
- 4K Ultra HD resolution
- Model: NANO80T6A
- NanoCell technology
- Smart TV platform
- HDR10 support
- Massive screen size
- Wide viewing angles
- Perfect for home theaters
- Premium viewing experience''',
                'price': 3200000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 3,
                'featured': True,
            },
            {
                'name': 'Hisense TV ULED 75 Inch U7Q 4K Smart',
                'slug': 'hisense-tv-uled-75-inch-u7q-4k-smart',
                'description': '''Hisense TV ULED 75 Inch U7Q 4K Smart. Features:
- 75 inch ULED display
- 4K Ultra HD resolution
- Model: U7Q
- ULED technology
- Smart TV platform
- HDR support
- Large screen experience
- Enhanced picture quality
- Perfect for large rooms
- Great value for money''',
                'price': 1200000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 5,
                'featured': True,
            },
        ]

        created_count = 0
        updated_count = 0

        for product_data in tv_products:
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
                f'\n✅ Successfully processed TV products!\n'
                f'   Created: {created_count}\n'
                f'   Updated: {updated_count}\n'
                f'   Total TV products: {Product.objects.filter(category=category).count()}'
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



