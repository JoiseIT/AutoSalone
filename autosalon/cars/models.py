from django.db import models
from django.contrib.auth.models import User


class Brand(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Car(models.Model):

    TRANSMISSION_CHOICES = [
        ('manual', 'Механическая'),
        ('auto', 'Автоматическая'),
        ('robot', 'Робот'),
        ('cvt', 'Вариатор'),
    ]

    ENGINE_CHOICES = [
        ('petrol', 'Бензин'),
        ('diesel', 'Дизель'),
        ('hybrid', 'Гибрид'),
        ('electric', 'Электро'),
    ]

    brand = models.ForeignKey(Brand, on_delete=models.CASCADE)
    model = models.CharField(max_length=100)
    year = models.PositiveIntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)

    transmission = models.CharField(
        max_length=20,
        choices=TRANSMISSION_CHOICES
    )

    mileage = models.PositiveIntegerField(
        verbose_name='Пробег (км)'
    )

    engine_type = models.CharField(
        max_length=20,
        choices=ENGINE_CHOICES
    )

    is_available = models.BooleanField(default=True)
    image = models.ImageField(upload_to='cars/', blank=True, null=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return f"{self.brand} {self.model}"


class CarImage(models.Model):
    car = models.ForeignKey(
        Car,
        on_delete=models.CASCADE,
        related_name='images'
    )
    image = models.ImageField(upload_to='cars/gallery/')

    def __str__(self):
        return f"Фото для {self.car}"


class Favorite(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    car = models.ForeignKey(Car, on_delete=models.CASCADE)

    class Meta:
        unique_together = ('user', 'car')

    def __str__(self):
        return f"{self.user} — {self.car}"