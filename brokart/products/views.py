from django.shortcuts import render

def index(request):
    return render(request,'index.html')
def list_products(request):
    return render(request,'products.html')
def cart(request):
    return render(request,'cart.html')