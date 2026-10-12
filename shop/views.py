from django.shortcuts import render
from .models import Product, Category
from django.core.paginator import Paginator
def product_list(request):
    products = Product.objects.all()

    # ===== ФИЛЬТР ПО ЦЕНЕ =====
    min_price = request.GET.get('min_price')
    max_price = request.GET.get('max_price')

    if min_price:
        products = products.filter(price__gte=min_price)

    if max_price:
        products = products.filter(price__lte=max_price)

    # ===== ФИЛЬТР ПО КАТЕГОРИИ =====
    category = request.GET.get('category')
    if category:
        products = products.filter(category__id=category)

    # ===== СОРТИРОВКА =====
    sort = request.GET.get('sort')

    if sort == 'price_asc':
        products = products.order_by('price')

    elif sort == 'price_desc':
        products = products.order_by('-price')

    elif sort == 'oldest':
        products = products.order_by('created_at')

    else:
        products = products.order_by('-created_at')

    # ===== ПАГИНАЦИЯ =====
    paginator = Paginator(products, 4)   # 4 товара на страницу
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    categories = Category.objects.all()
    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        return render(request, 'shop/product_partial.html', {
            'page_obj': page_obj,
        })    

    return render(request, 'shop/product_list.html', {
        'page_obj': page_obj,
        'categories': categories
    })
from django.utils import timezone
from datetime import timedelta
from django.db.models import Sum
from .models import Order, OrderItem
def recent_orders(request):
    last_30_days = timezone.now() - timedelta(days=30)
    orders = Order.objects.filter(created_at__gte=last_30_days)

    return render(request, 'shop/recent_orders.html', {
        'orders': orders
    })
def popular_products(request):
    products = (
        OrderItem.objects
        .values('product__name')
        .annotate(total_sold=Sum('quantity'))
        .order_by('-total_sold')
    )

    return render(request, 'shop/popular_products.html', {
        'products': products
    })
def combined_filter(request):
    products = Product.objects.all()

    min_price = request.GET.get('min_price')
    if min_price:
        products = products.filter(price__gte=min_price)

    sort = request.GET.get('sort')
    if sort == 'price_desc':
        products = products.order_by('-price')

    return render(request, 'shop/combined_filter.html', {
        'products': products
    })
