from django.contrib import admin
from .models import Product, Order

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('title', 'price', 'category', 'date')
    search_fields = ('title', 'category')

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('name', 'genre', 'created_at')
    list_filter = ('genre', 'created_at')