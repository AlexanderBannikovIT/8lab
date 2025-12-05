# accounts/models.py
from django.db import models
from django.contrib.auth import get_user_model
from django.db.models.signals import post_save
from django.dispatch import receiver

User = get_user_model()

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone = models.CharField("Телефон", max_length=20, blank=True)

    def __str__(self):
        return self.user.username

class Car(models.Model):
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='cars')
    make = models.CharField("Марка", max_length=100)
    model = models.CharField("Модель", max_length=100)
    year = models.PositiveSmallIntegerField("Год", null=True, blank=True)
    plate = models.CharField("Номер", max_length=20)

    def __str__(self):
        return f"{self.make} {self.model} ({self.plate})"

# ----------------------------
# Сигнал: автосоздание Profile
# ----------------------------
# Важно: располагай код сигнала внизу файла, после определения Profile.
# Добавляем dispatch_uid, чтобы избежать двойной регистрации при автоперезагрузке dev-сервера.
@receiver(post_save, sender=User, dispatch_uid="accounts_create_profile")
def create_profile(sender, instance, created, **kwargs):
    if created:
        # создаём профиль при создании пользователя
        Profile.objects.create(user=instance)
