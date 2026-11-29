from django.urls import path
from . import views


urlpatterns = [
    path('cart/', views.cart,name='cart'),
    path('addtocart/<pk>/', views.addtocart,name='addtocart'),
    path('remove/<pk>/', views.remove,name='remove')
    
]