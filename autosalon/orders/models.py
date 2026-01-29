from django.db import models
from django.contrib.auth.models import User
from cars.models import Car

class Order(models.Model):
    STATUS_CHOICES = [
        ('new', 'Новая'),
        ('process', 'В обработке'),
        ('done', 'Завершена'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    car = models.ForeignKey(Car, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='new'
    )

    def __str__(self):
        return f"Заявка №{self.id}"
