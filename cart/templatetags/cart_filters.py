from django import template
register = template.Library()

@register.filter(name='get_quantity')
def get_cart_quantity(cart, movie_id):
    return cart.get(str(movie_id), 0)

@register.filter(name='get_cart')
def get_cart(carts, cart_number):
    return carts.get(str(cart_number), {})
