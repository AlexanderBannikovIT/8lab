from django.shortcuts import render, redirect, get_object_or_404
from services.models import Service
from .models import Order, OrderItem
from django.contrib.auth.decorators import login_required

def cart_add(request, service_id):
    cart = request.session.get('cart', {})
    cart[str(service_id)] = cart.get(str(service_id), 0) + 1
    request.session['cart'] = cart
    return redirect('orders:cart_detail')

def cart_remove(request, service_id):
    cart = request.session.get('cart', {})
    cart.pop(str(service_id), None)
    request.session['cart'] = cart
    return redirect('orders:cart_detail')

def cart_detail(request):
    cart = request.session.get('cart', {})
    items = []
    total = 0
    for sid, qty in cart.items():
        try:
            service = Service.objects.get(pk=sid)
        except Service.DoesNotExist:
            continue
        line_total = service.price * qty
        items.append({'service':service,'quantity':qty,'line_total':line_total})
        total += line_total
    return render(request, 'orders/cart.html', {'items':items,'total':total})

@login_required
def checkout(request):
    cart = request.session.get('cart', {})
    if not cart:
        return redirect('services:list')
    car = request.user.cars.first()  # простое поведение — выбираем первую машину
    order = Order.objects.create(client=request.user, car=car, total=0)
    total = 0
    for sid, qty in cart.items():
        service = Service.objects.get(pk=sid)
        item = OrderItem.objects.create(order=order, service=service, quantity=qty, price=service.price)
        total += service.price * qty
    order.total = total
    order.save()
    request.session['cart'] = {}
    return redirect('orders:order_detail', pk=order.pk)

@login_required
def order_detail(request, pk):
    order = get_object_or_404(Order, pk=pk, client=request.user)
    return render(request, 'orders/detail.html', {'order':order})
