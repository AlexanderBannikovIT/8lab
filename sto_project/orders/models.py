from django.db import models
from django.contrib.auth.models import User
from services.models import Service
from accounts.models import Car

class Order(models.Model):
    STATUS_CHOICES = [
        ('new', 'Новый'),
        ('in_progress', 'В работе'),
        ('done', 'Выполнен'),
        ('cancelled', 'Отменён'),
    ]
    client = models.ForeignKey(User, on_delete=models.CASCADE, related_name='orders')
    car = models.ForeignKey(Car, on_delete=models.SET_NULL, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField("Статус", max_length=20, choices=STATUS_CHOICES, default='new')
    total = models.DecimalField("Сумма", max_digits=10, decimal_places=2, default=0)

    def __str__(self):
        return f"Заказ #{self.id} — {self.client.username}"

class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    service = models.ForeignKey(Service, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    price = models.DecimalField(max_digits=8, decimal_places=2)

    def save(self, *args, **kwargs):
        # по умолчанию цена — цена услуги
        if not self.price:
            self.price = self.service.price
        super().save(*args, **kwargs)
