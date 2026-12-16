from django.urls import path
from . import views


urlpatterns = [
    path('', views.index, name='index'),
    path('list_products/', views.list_products,name='list_products'),
    path('product_details/<pk>', views.product_details,name='product_details'),
    path('api/products/', views.product_api, name='product_api'),
    
    
]