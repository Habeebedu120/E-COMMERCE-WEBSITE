from .utils import get_or_create_cart


def cart(request):
    cart = get_or_create_cart(request)
    return {
        'cart': cart,
        'cart_items_count': cart.total_items,
        'cart_total': cart.total_price,
    }

