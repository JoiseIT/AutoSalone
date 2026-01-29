from django.shortcuts import redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from cars.models import Car
from .models import Order
from django.shortcuts import render

@login_required
def create_order(request, car_id):
    car = get_object_or_404(Car, id=car_id)

    if not car.is_available:
        return redirect('car_list')

    Order.objects.create(
        user=request.user,
        car=car
    )

    return redirect('my_orders')

@login_required
def my_orders(request):
    orders = Order.objects.filter(user=request.user)
    return render(request, 'orders/my_orders.html', {'orders': orders})
