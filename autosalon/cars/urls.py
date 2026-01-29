from django.urls import path
from .views import car_list, car_detail, toggle_favorite, favorites_list

urlpatterns = [
    path('', car_list, name='car_list'),
    path('<int:pk>/', car_detail, name='car_detail'),
    path('favorite/<int:car_id>/', toggle_favorite, name='toggle_favorite'),
    path('favorites/', favorites_list, name='favorites'),
]
