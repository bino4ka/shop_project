from django.shortcuts import render
from .models import Product

def catalog_view(request):
    # Получаем все товары скллайт
    items = Product.objects.all().order_by('-updated_at')
    
    # Отправляем их в шаблон
    return render(request, 'products/list.html', {'products': items})