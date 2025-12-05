from django.shortcuts import render, get_object_or_404, redirect
from .models import Category, Service

def service_list(request, category_id=None):
    categories = Category.objects.all()
    services = Service.objects.select_related('category').all()
    if category_id:
        services = services.filter(category_id=category_id)
    return render(request, 'services/list.html', {'services':services,'categories':categories})

def service_detail(request, pk):
    service = get_object_or_404(Service, pk=pk)
    return render(request, 'services/detail.html', {'service':service})
