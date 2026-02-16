from django.urls import path
from . import views

urlpatterns = [
    path('', views.product_list, name='product_list'),
    path('recent-orders/', views.recent_orders, name='recent_orders'),
    path('popular-products/', views.popular_products, name='popular_products'),
    path('combined-filter/', views.combined_filter, name='combined_filter'),
]
