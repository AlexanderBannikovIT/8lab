# accounts/apps.py
from django.apps import AppConfig

class AccountsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'accounts'

    def ready(self):
        # этот импорт гарантирует, что accounts.models (и сигнал в нём) будет импортирован
        # при готовности приложения (App registry ready)
        import accounts.models  # noqa: F401
