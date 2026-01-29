from django.urls import path
from .views import create_order, my_orders

urlpatterns = [
    path('create/<int:car_id>/', create_order, name='create_order'),
    path('my/', my_orders, name='my_orders'),
]
