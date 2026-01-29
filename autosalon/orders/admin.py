from django.contrib import admin
from .models import Order

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'car', 'status', 'created_at')
    list_filter = ('status', 'created_at')
    list_editable = ('status',)

    def save_model(self, request, obj, form, change):
        if obj.status == 'done':
            obj.car.is_available = False
            obj.car.save()
        super().save_model(request, obj, form, change)
