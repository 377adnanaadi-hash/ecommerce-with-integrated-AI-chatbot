from django.urls import path
from . import views


urlpatterns = [
    path('cart/', views.cart,name='cart'),
    path('addtocart/', views.addtocart,name='addtocart'),
    path('remove/<pk>', views.remove,name='remove'),
    path('checkout', views.checkout,name='checkout'),
    path('order/', views.order,name='orders'),
   
    
]