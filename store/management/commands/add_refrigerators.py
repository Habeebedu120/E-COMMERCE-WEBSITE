from django.core.management.base import BaseCommand
from django.utils.text import slugify
from store.models import Category, Product


class Command(BaseCommand):
    help = 'Adds refrigerator products from fouanistore.com'

    def handle(self, *args, **options):
        # Get the Refrigerator category
        try:
            category = Category.objects.get(slug='refrigerator')
        except Category.DoesNotExist:
            self.stdout.write(
                self.style.ERROR('❌ Refrigerator category not found. Please run: python manage.py add_categories')
            )
            return

        # Refrigerator products from fouanistore.com
        refrigerators = [
            {
                'name': 'LG Top Freezer Refrigerator 438L (GL-C502HLCL)',
                'slug': 'lg-top-freezer-refrigerator-438l-gl-c502hlcl',
                'description': '''LG Top Freezer Refrigerator 438L. Features:
- Model: GL-C502HLCL
- 438L total capacity
- Top freezer design
- Energy efficient operation
- LED lighting
- Adjustable shelves
- Fresh food compartment
- Freezer compartment
- Durable construction
- Modern design
- Perfect for medium to large families''',
                'price': 450000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 104,
                'featured': True,
            },
            {
                'name': 'LG Top Freezer Refrigerator 219L (GV-B212PLGB)',
                'slug': 'lg-top-freezer-refrigerator-219l-gv-b212plgb',
                'description': '''LG Top Freezer Refrigerator 219L. Features:
- Model: GV-B212PLGB
- 219L total capacity
- Top freezer design
- Compact size perfect for small families
- Energy efficient
- LED interior lighting
- Adjustable glass shelves
- Fresh food storage
- Freezer compartment
- Reliable performance
- Space-saving design''',
                'price': 280000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 160,
                'featured': True,
            },
            {
                'name': 'Hisense SxS Refrigerator 628L (82WS-RC)',
                'slug': 'hisense-sxs-refrigerator-628l-82ws-rc',
                'description': '''Hisense Side-by-Side Refrigerator 628L. Features:
- Model: 82WS-RC
- 628L total capacity
- Side-by-side design
- Large storage space
- Energy efficient operation
- LED lighting
- Adjustable shelves and drawers
- Fresh food and freezer sections
- Modern stainless steel design
- Perfect for large families
- Advanced cooling technology''',
                'price': 850000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 92,
                'featured': False,
            },
            {
                'name': 'Hisense SxS Refrigerator 634L (87WS-RC)',
                'slug': 'hisense-sxs-refrigerator-634l-87ws-rc',
                'description': '''Hisense Side-by-Side Refrigerator 634L. Features:
- Model: 87WS-RC
- 634L total capacity
- Side-by-side design
- Spacious storage
- Energy efficient
- LED interior lighting
- Adjustable shelves
- Fresh food compartment
- Large freezer section
- Modern design
- Ideal for large families''',
                'price': 900000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 92,
                'featured': False,
            },
            {
                'name': 'Hisense Top Freezer Refrigerator 154L (200DR)',
                'slug': 'hisense-top-freezer-refrigerator-154l-200dr',
                'description': '''Hisense Top Freezer Refrigerator 154L. Features:
- Model: 200DR
- 154L total capacity
- Top freezer design
- Compact size
- Energy efficient operation
- LED lighting
- Adjustable shelves
- Fresh food storage
- Freezer compartment
- Perfect for small families or single use
- Affordable and reliable''',
                'price': 180000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 130,
                'featured': False,
            },
            {
                'name': 'LG Single Door Refrigerator 199L (GN-Y331SLBB/SLSR)',
                'slug': 'lg-single-door-refrigerator-199l-gn-y331slbb-slsr',
                'description': '''LG Single Door Refrigerator 199L. Features:
- Model: GN-Y331SLBB/SLSR
- 199L capacity
- Single door design
- Compact and space-saving
- Energy efficient
- LED lighting
- Adjustable shelves
- Fresh food storage
- Small freezer compartment
- Perfect for small spaces
- Reliable performance''',
                'price': 220000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 139,
                'featured': False,
            },
            {
                'name': 'LG Chest Freezer 280L (GCS315SQFG)',
                'slug': 'lg-chest-freezer-280l-gcs315sqfg',
                'description': '''LG Chest Freezer 280L. Features:
- Model: GCS315SQFG
- 280L capacity
- Chest freezer design
- Large storage space
- Energy efficient operation
- Fast freezing technology
- Adjustable temperature control
- Durable construction
- Perfect for bulk storage
- Ideal for homes and businesses
- Reliable freezing performance''',
                'price': 350000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 0,  # Sold Out
                'featured': False,
            },
            {
                'name': 'Hisense Chest Freezer 198L (FC260)',
                'slug': 'hisense-chest-freezer-198l-fc260',
                'description': '''Hisense Chest Freezer 198L. Features:
- Model: FC260
- 198L capacity
- Chest freezer design
- Compact size
- Energy efficient
- Fast freezing capability
- Temperature control
- Durable construction
- Perfect for small to medium storage needs
- Reliable performance
- Affordable price''',
                'price': 250000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 202,
                'featured': False,
            },
            {
                'name': 'Hisense FC250SH 189L Chest Freezer',
                'slug': 'hisense-fc250sh-189l-chest-freezer',
                'description': '''Hisense FC250SH 189L Chest Freezer. Features:
- Model: FC250SH
- 189L capacity
- Chest freezer design
- Compact and efficient
- Energy saving operation
- Fast freezing technology
- Adjustable temperature
- Durable build quality
- Perfect for small families
- Reliable freezing performance
- Space-saving design''',
                'price': 230000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 0,  # Sold Out
                'featured': False,
            },
        ]

        created_count = 0
        updated_count = 0

        for product_data in refrigerators:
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
                f'\n✅ Successfully processed refrigerator products!\n'
                f'   Created: {created_count}\n'
                f'   Updated: {updated_count}\n'
                f'   Total refrigerator products: {Product.objects.filter(category=category).count()}'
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



