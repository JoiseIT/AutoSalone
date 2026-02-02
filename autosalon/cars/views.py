from django.shortcuts import render, get_object_or_404, redirect
from .models import Car
from django.contrib.auth.decorators import login_required
from .models import Favorite


def car_list(request):
    cars = Car.objects.filter(is_available=True)

    sort = request.GET.get('sort')

    if sort == 'brand':
        cars = cars.order_by('brand__name')
    elif sort == 'model':
        cars = cars.order_by('model')
    elif sort == 'year':
        cars = cars.order_by('-year')
    elif sort == 'price':
        cars = cars.order_by('price')

    context = {
        'cars': cars,
        'current_sort': sort
    }
    return render(request, 'cars/car_list.html', context)


def car_detail(request, pk):
    car = get_object_or_404(Car, pk=pk)
    return render(request, 'cars/car_detail.html', {'car': car})


@login_required
def toggle_favorite(request, car_id):
    car = get_object_or_404(Car, id=car_id)

    fav, created = Favorite.objects.get_or_create(
        user=request.user,
        car=car
    )

    if not created:
        fav.delete()

    return redirect('car_detail', pk=car.id)


@login_required
def favorites_list(request):
    favorites = Favorite.objects.filter(user=request.user)
    return render(request, 'cars/favorites.html', {'favorites': favorites})