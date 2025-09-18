from django.shortcuts import render
from django.shortcuts import get_object_or_404, redirect
from movies.models import Movie
from .utils import calculate_cart_total
from .models import Order, Item
from django.contrib.auth.decorators import login_required

# Helper to get or create carts dict in session
def get_carts(request):
    if 'carts' not in request.session:
        request.session['carts'] = {str(i): {} for i in range(1, 4)}
    return request.session['carts']

def index(request, cart_number=1):
    carts = get_carts(request)
    cart = carts.get(str(cart_number), {})
    movie_ids = list(cart.keys())
    movies_in_cart = Movie.objects.filter(id__in=movie_ids) if movie_ids else []
    cart_total = calculate_cart_total(cart, movies_in_cart) if movie_ids else 0
    template_data = {
        'title': 'Cart',
        'movies_in_cart': movies_in_cart,
        'cart_total': cart_total,
        'cart_number': cart_number,
    }
    return render(request, 'cart/index.html', {'template_data': template_data})

def add(request, id, cart_number=1):
    get_object_or_404(Movie, id=id)
    carts = get_carts(request)
    cart = carts.get(str(cart_number), {})
    cart[str(id)] = request.POST['quantity']
    carts[str(cart_number)] = cart
    request.session['carts'] = carts
    return redirect('cart.index', cart_number=cart_number)

def clear(request, cart_number=1):
    carts = get_carts(request)
    carts[str(cart_number)] = {}
    request.session['carts'] = carts
    return redirect('cart.index', cart_number=cart_number)

@login_required
def purchase(request, cart_number=1):
    carts = get_carts(request)
    cart = carts.get(str(cart_number), {})
    movie_ids = list(cart.keys())
    if not movie_ids:
        return redirect('cart.index', cart_number=cart_number)
    movies_in_cart = Movie.objects.filter(id__in=movie_ids)
    cart_total = calculate_cart_total(cart, movies_in_cart)
    order = Order()
    order.user = request.user
    order.total = cart_total
    order.save()
    for movie in movies_in_cart:
        item = Item()
        item.movie = movie
        item.price = movie.price
        item.quantity = int(cart[str(movie.id)])
        item.order = order
        item.save()
    carts[str(cart_number)] = {}
    request.session['carts'] = carts
    template_data = {'order_id': order.id}
    return render(request, 'cart/purchase.html', {'template_data': template_data})