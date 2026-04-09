from django.shortcuts import render, redirect
from .models import Product, Order 

def index(request):
    success = False
    #  сохранения заявки
    if request.method == 'POST' and 'order_submit' in request.POST:
        name = request.POST.get('name')
        email = request.POST.get('email')
        genre = request.POST.get('genre')
        message = request.POST.get('message')
        
        Order.objects.create(name=name, email=email, genre=genre, message=message)
        success = True

    #  отображения товаров
    query = request.GET.get('q')
    selected_category = request.GET.get('category')
    categories = Product.objects.values_list('category', flat=True).distinct()
    
    items = Product.objects.all()
    if query:
        items = items.filter(title__icontains=query)
    if selected_category:
        items = items.filter(category=selected_category)

    
    return render(request, 'shop/index.html', {
        'products': items,
        'categories': categories,
        'success': success
    })

def update_db(request):
    return redirect('index')