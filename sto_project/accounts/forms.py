from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Profile


class RegisterForm(UserCreationForm):
    username = forms.CharField(
        label="Имя пользователя",
        help_text="Введите имя пользователя (только буквы, цифры и символы @/./+/-/_).",
        widget=forms.TextInput(attrs={"placeholder": "Введите имя пользователя"})
    )

    email = forms.EmailField(
        label="Электронная почта",
        help_text="Введите действующий email.",
        widget=forms.EmailInput(attrs={"placeholder": "example@mail.ru"})
    )

    phone = forms.CharField(
        label="Телефон",
        help_text="Введите номер телефона.",
        widget=forms.TextInput(attrs={"placeholder": "+7 (999) 123-45-67"})
    )

    password1 = forms.CharField(
        label="Пароль",
        help_text="Пароль должен содержать минимум 8 символов.",
        widget=forms.PasswordInput(attrs={"placeholder": "Введите пароль"})
    )

    password2 = forms.CharField(
        label="Подтверждение пароля",
        help_text="Введите пароль ещё раз.",
        widget=forms.PasswordInput(attrs={"placeholder": "Повторите пароль"})
    )

    class Meta:
        model = User
        fields = ["username", "email", "phone", "password1", "password2"]

    def save(self, commit=True):
        """Создание пользователя + сохранение телефона в профиль."""
        user = super().save(commit=commit)

        phone = self.cleaned_data.get("phone")

        # профиль создаётся сигналом — просто дополняем
        profile = user.profile
        profile.phone = phone or ""

        if commit:
            profile.save()

        return user
