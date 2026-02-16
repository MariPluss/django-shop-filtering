from django.contrib import admin
from .models import Category, Product, Order, OrderItem

admin.site.register(Category)   # ← добавить
admin.site.register(Product)
admin.site.register(Order)
admin.site.register(OrderItem)
