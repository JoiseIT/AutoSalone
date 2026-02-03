from django.shortcuts import render, get_object_or_404, redirect
from .models import Car
from django.contrib.auth.decorators import login_required
from .models import Favorite
from django.db.models import Q


def car_list(request):
    cars = Car.objects.filter(is_available=True)

    # 🔍 ПОИСК
    query = request.GET.get('q')
    if query:
        cars = cars.filter(
            Q(brand__name__icontains=query) |
            Q(model__icontains=query)
        )

    # 🔀 СОРТИРОВКА
    sort = request.GET.get('sort')

    sort_options = {
        'brand_asc': 'brand__name',
        'brand_desc': '-brand__name',
        'model_asc': 'model',
        'model_desc': '-model',
        'year_asc': 'year',
        'year_desc': '-year',
        'price_asc': 'price',
        'price_desc': '-price',
    }

    if sort in sort_options:
        cars = cars.order_by(sort_options[sort])

    context = {
        'cars': cars,
        'query': query,
        'current_sort': sort,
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