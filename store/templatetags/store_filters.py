from django import template

register = template.Library()


@register.filter(name='currency')
def currency(value):
    """Format value as Nigerian Naira currency"""
    if value is None:
        return "NGN 0"
    try:
        # Format with comma separators
        return f"NGN {value:,.2f}".replace('.00', '')
    except (ValueError, TypeError):
        return f"NGN {value}"



