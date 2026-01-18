from django.core.management.base import BaseCommand
from django.utils.text import slugify
from store.models import Category, Product


class Command(BaseCommand):
    help = 'Adds power solution products from fouanistore.com'

    def handle(self, *args, **options):
        # Get the Power Solution category
        try:
            category = Category.objects.get(slug='power-solution')
        except Category.DoesNotExist:
            self.stdout.write(
                self.style.ERROR('❌ Power Solution category not found. Please run: python manage.py add_categories')
            )
            return

        # Power solution products from fouanistore.com
        power_products = [
            {
                'name': 'Jinko 530W Bifacial N-Type Solar Panel',
                'slug': 'jinko-530w-bifacial-n-type-solar-panel',
                'description': '''Jinko 530W Bifacial N-Type Solar Panel. Features:
- High efficiency bifacial N-Type technology
- 530W power output
- Bifacial design captures light from both sides
- Durable and weather-resistant construction
- Long lifespan with minimal degradation
- Perfect for residential and commercial solar installations
- Industry-leading performance and reliability''',
                'price': 150000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 935,
                'featured': True,
            },
            {
                'name': 'Growatt Hybrid Inverter SPF | ES Series | 3.5kW 48V (3500ES)',
                'slug': 'growatt-hybrid-inverter-spf-es-series-3-5kw-48v-3500es',
                'description': '''Growatt Hybrid Inverter SPF ES Series 3.5kW 48V. Features:
- Model: 3500ES
- 3.5kW power capacity
- 48V system voltage
- Hybrid inverter for solar and battery systems
- Grid-tie and off-grid capabilities
- Advanced MPPT solar charge controller
- Battery management system
- LCD display for monitoring
- Reliable and efficient power conversion''',
                'price': 450000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 0,  # Sold Out
                'featured': False,
            },
            {
                'name': 'Growatt Hybrid Inverter SPF | ES Series | 5kW 48V (5000ES)',
                'slug': 'growatt-hybrid-inverter-spf-es-series-5kw-48v-5000es',
                'description': '''Growatt Hybrid Inverter SPF ES Series 5kW 48V. Features:
- Model: 5000ES
- 5kW power capacity
- 48V system voltage
- Hybrid inverter technology
- Grid-tie and off-grid operation
- Advanced MPPT charge controller
- Battery management system
- User-friendly LCD interface
- High efficiency power conversion
- Suitable for medium to large solar installations''',
                'price': 650000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 551,
                'featured': True,
            },
            {
                'name': 'Growatt Low Voltage LiFePO4 Battery 5.5kWH (HOPE_5.5L-A1)',
                'slug': 'growatt-low-voltage-lifepo4-battery-5-5kwh-hope-5-5l-a1',
                'description': '''Growatt Low Voltage LiFePO4 Battery 5.5kWH. Features:
- Model: HOPE_5.5L-A1
- 5.5kWH capacity
- LiFePO4 (Lithium Iron Phosphate) technology
- Low voltage design
- Long cycle life (6000+ cycles)
- High safety and stability
- Compact design
- Easy installation
- Perfect for home energy storage systems
- Compatible with Growatt inverters''',
                'price': 850000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 693,
                'featured': False,
            },
            {
                'name': 'Huawei Power-M 5kW Power Module Inverter + 10kWh Battery',
                'slug': 'huawei-power-m-5kw-power-module-inverter-10kwh-battery',
                'description': '''Huawei Power-M 5kW Power Module Inverter with 10kWh Battery. Features:
- 5kW inverter capacity
- 10kWh battery storage
- Complete power solution package
- Advanced power management
- Smart energy optimization
- Grid-tie and backup power capabilities
- High efficiency conversion
- Long-lasting battery technology
- User-friendly monitoring system
- Professional installation recommended''',
                'price': 2500000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 494,
                'featured': True,
            },
            {
                'name': 'Huawei iSite Power 5KW Battery',
                'slug': 'huawei-isite-power-5kw-battery',
                'description': '''Huawei iSite Power 5KW Battery. Features:
- 5kW battery capacity
- Advanced lithium battery technology
- High energy density
- Long cycle life
- Fast charging capability
- Compact and modular design
- Smart battery management system
- Safety protection features
- Compatible with Huawei inverters
- Ideal for residential and commercial use''',
                'price': 1200000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 512,
                'featured': False,
            },
            {
                'name': 'Huawei Power-M 2.5kW Power Module Inverter + 5kWh Battery',
                'slug': 'huawei-power-m-2-5kw-power-module-inverter-5kwh-battery',
                'description': '''Huawei Power-M 2.5kW Power Module Inverter with 5kWh Battery. Features:
- 2.5kW inverter capacity
- 5kWh battery storage
- Complete solar power solution
- Compact design for residential use
- Advanced power management
- Grid-tie and backup capabilities
- High efficiency operation
- Smart energy optimization
- Easy installation and setup
- Reliable performance''',
                'price': 1500000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 495,
                'featured': False,
            },
            {
                'name': 'Pylontech UF5000 5.12 kWh Lithium Ion Battery',
                'slug': 'pylontech-uf5000-5-12-kwh-lithium-ion-battery',
                'description': '''Pylontech UF5000 5.12 kWh Lithium Ion Battery. Features:
- Model: UF5000
- 5.12 kWh capacity
- Lithium Ion technology
- High energy density
- Long cycle life (6000+ cycles)
- Modular and expandable design
- Advanced BMS (Battery Management System)
- Safety protection features
- Compatible with most inverters
- Professional grade quality
- Perfect for home and commercial energy storage''',
                'price': 950000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 554,
                'featured': False,
            },
            {
                'name': 'Deye Hybrid Inverter 8kW',
                'slug': 'deye-hybrid-inverter-8kw',
                'description': '''Deye Hybrid Inverter 8kW. Features:
- 8kW power capacity
- Hybrid inverter technology
- Grid-tie and off-grid operation
- Advanced MPPT solar charge controller
- Battery management system
- High efficiency conversion
- LCD display for monitoring
- Multiple protection features
- Suitable for large solar installations
- Professional grade performance
- Reliable and durable construction''',
                'price': 1200000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 688,
                'featured': True,
            },
            {
                'name': 'Deye Hybrid Inverter 12kW',
                'slug': 'deye-hybrid-inverter-12kw',
                'description': '''Deye Hybrid Inverter 12kW. Features:
- 12kW high power capacity
- Hybrid inverter technology
- Grid-tie and off-grid capabilities
- Advanced MPPT charge controller
- Battery management system
- High efficiency operation
- Professional monitoring interface
- Multiple safety protections
- Ideal for large commercial installations
- Robust and reliable design
- Maximum power output for demanding applications''',
                'price': 1800000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 0,  # Sold Out
                'featured': False,
            },
            {
                'name': 'Deye Low Voltage LiFePO4 Battery 5.12 KWH',
                'slug': 'deye-low-voltage-lifepo4-battery-5-12-kwh',
                'description': '''Deye Low Voltage LiFePO4 Battery 5.12 KWH. Features:
- 5.12 KWH capacity
- LiFePO4 (Lithium Iron Phosphate) technology
- Low voltage design
- Long cycle life (6000+ cycles)
- High safety standards
- Compact and efficient design
- Easy installation
- Advanced BMS protection
- Compatible with Deye inverters
- Perfect for residential energy storage
- Reliable and maintenance-free operation''',
                'price': 900000.00,  # NGN - placeholder price
                'discount_price': None,
                'stock': 792,
                'featured': False,
            },
        ]

        created_count = 0
        updated_count = 0

        for product_data in power_products:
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
                f'\n✅ Successfully processed power solution products!\n'
                f'   Created: {created_count}\n'
                f'   Updated: {updated_count}\n'
                f'   Total power solution products: {Product.objects.filter(category=category).count()}'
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



