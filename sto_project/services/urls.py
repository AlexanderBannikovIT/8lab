from django.urls import path
from .views import service_list, service_detail

app_name = 'services'
urlpatterns = [
    path('', service_list, name='list'),
    path('category/<int:category_id>/', service_list, name='by_category'),
    path('<int:pk>/', service_detail, name='detail'),
]
