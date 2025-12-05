from django.contrib import admin
from django.urls import path, include
from django.contrib.auth.views import LogoutView  # <-- импорт добавлен

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('accounts.urls')),
    path('services/', include('services.urls')),
    path('orders/', include('orders.urls')),
    path('logout/', LogoutView.as_view(next_page='/'), name='logout'),
    path('', include('services.urls')),  # корень — список услуг
]
