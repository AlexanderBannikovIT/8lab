from django.urls import path
from . import views

app_name = 'orders'
urlpatterns = [
    path('cart/add/<int:service_id>/', views.cart_add, name='cart_add'),
    path('cart/remove/<int:service_id>/', views.cart_remove, name='cart_remove'),
    path('cart/', views.cart_detail, name='cart_detail'),
    path('checkout/', views.checkout, name='checkout'),
    path('order/<int:pk>/', views.order_detail, name='order_detail'),
]
