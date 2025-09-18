from django.urls import path
from . import views

urlpatterns = [
    path('<int:cart_number>/', views.index, name='cart.index'),
    path('<int:cart_number>/<int:id>/add/', views.add, name='cart.add'),
    path('<int:cart_number>/clear/', views.clear, name='cart.clear'),
    path('<int:cart_number>/purchase/', views.purchase, name='cart.purchase'),
]