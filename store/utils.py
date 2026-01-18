from django.templatetags.static import static

from .models import Cart


CATEGORY_IMAGE_PLACEHOLDERS = {
    'audio': 'https://images.unsplash.com/photo-1511379938547-c1f69419868d?auto=format&fit=crop&w=400&q=80',
    'refrigerator': 'https://images.unsplash.com/photo-1582719366764-27b5c1e0b055?auto=format&fit=crop&w=400&q=80',
    'washing-machines': 'https://images.unsplash.com/photo-1581578731548-c64695cc6952?auto=format&fit=crop&w=400&q=80',
    'tvs': 'https://images.unsplash.com/photo-1587829741301-dc798b83add3?auto=format&fit=crop&w=400&q=80',
    'acs': 'https://images.unsplash.com/photo-1505576633757-0a05131bcd52?auto=format&fit=crop&w=400&q=80',
    'small-appliances-fans': 'https://images.unsplash.com/photo-1481349518771-20055b2a7b24?auto=format&fit=crop&w=400&q=80',
    'power-solution': 'https://images.unsplash.com/photo-1509395176047-4a66953fd231?auto=format&fit=crop&w=400&q=80',
    'furnitures': 'https://images.unsplash.com/photo-1484100356142-db6ab6244067?auto=format&fit=crop&w=400&q=80',
}

DEFAULT_CATEGORY_IMAGE = static('images/use.jpg')


def get_or_create_cart(request):
    if request.user.is_authenticated:
        cart, created = Cart.objects.get_or_create(user=request.user)
    else:
        if not request.session.session_key:
            request.session.create()
        cart, created = Cart.objects.get_or_create(session_key=request.session.session_key, user=None)
    return cart


def attach_category_image_placeholders(categories):
    for category in categories:
        if getattr(category, 'image', None):
            category.display_image = category.image.url
        else:
            category.display_image = CATEGORY_IMAGE_PLACEHOLDERS.get(
                category.slug,
                DEFAULT_CATEGORY_IMAGE,
            )
    return categories

