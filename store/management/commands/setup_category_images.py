from django.core.management.base import BaseCommand
from store.models import Category
import os
from django.conf import settings


class Command(BaseCommand):
    help = 'Sets up category images and provides instructions'

    def handle(self, *args, **options):
        categories = Category.objects.all()
        
        self.stdout.write(
            self.style.SUCCESS('\n📸 Category Images Setup Guide\n')
        )
        self.stdout.write(
            self.style.WARNING('=' * 60)
        )
        
        category_image_suggestions = {
            'audio': {
                'suggestion': 'speaker, soundbar, or audio equipment image',
                'keywords': 'audio, speaker, soundbar, music, sound'
            },
            'refrigerator': {
                'suggestion': 'refrigerator or freezer image',
                'keywords': 'refrigerator, fridge, freezer, cooling'
            },
            'washing-machines': {
                'suggestion': 'washing machine image',
                'keywords': 'washing machine, laundry, washer'
            },
            'tvs': {
                'suggestion': 'television or TV screen image',
                'keywords': 'television, TV, smart TV, display'
            },
            'acs': {
                'suggestion': 'air conditioner unit image',
                'keywords': 'air conditioner, AC, cooling, climate'
            },
            'small-appliances-fans': {
                'suggestion': 'fan or small kitchen appliance image',
                'keywords': 'fan, small appliance, kitchen, home'
            },
            'power-solution': {
                'suggestion': 'solar panel, inverter, or battery image',
                'keywords': 'solar, inverter, battery, power, energy'
            },
            'furnitures': {
                'suggestion': 'TV stand or furniture image',
                'keywords': 'furniture, TV stand, entertainment center'
            },
        }
        
        self.stdout.write(
            self.style.SUCCESS('\n📋 Instructions to Add Category Images:\n')
        )
        self.stdout.write(
            '1. Go to Admin Panel: http://127.0.0.1:8000/admin/\n'
            '2. Navigate to: Store → Categories\n'
            '3. Click on each category to edit\n'
            '4. Upload an image in the "Image" field\n'
            '5. Save the category\n\n'
        )
        
        self.stdout.write(
            self.style.SUCCESS('📁 Category Image Suggestions:\n')
        )
        
        for category in categories:
            suggestion = category_image_suggestions.get(
                category.slug, 
                {'suggestion': 'category-specific image', 'keywords': category.name.lower()}
            )
            
            self.stdout.write(
                f'\n✓ {category.name} ({category.slug}):'
            )
            self.stdout.write(
                f'   Suggested: {suggestion["suggestion"]}'
            )
            self.stdout.write(
                f'   Search keywords: {suggestion["keywords"]}'
            )
            if category.image:
                self.stdout.write(
                    self.style.SUCCESS(f'   ✅ Image already uploaded: {category.image.name}')
                )
            else:
                self.stdout.write(
                    self.style.WARNING('   ⚠️  No image uploaded yet')
                )
        
        self.stdout.write(
            self.style.SUCCESS('\n\n💡 Tips:\n')
        )
        self.stdout.write(
            '- Recommended image size: 300x300px or larger\n'
            '- Supported formats: JPG, PNG, GIF\n'
            '- Images will be stored in: media/categories/\n'
            '- You can download free images from:\n'
            '  * Unsplash.com\n'
            '  * Pexels.com\n'
            '  * Pixabay.com\n'
        )
        
        self.stdout.write(
            self.style.WARNING('\n' + '=' * 60)
        )
        self.stdout.write(
            self.style.SUCCESS('\n✅ Setup guide complete!\n')
        )

