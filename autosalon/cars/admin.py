from django.contrib import admin
from .models import Brand, Car, CarImage

@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)

class CarImageInline(admin.TabularInline):
    model = CarImage
    extra = 3

@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = (
        'brand',
        'model',
        'year',
        'price',
        'transmission',
        'engine_type',
        'mileage',
        'is_available'
    )

    list_filter = (
        'brand',
        'transmission',
        'engine_type',
        'year'
    )

    inlines = [CarImageInline]
