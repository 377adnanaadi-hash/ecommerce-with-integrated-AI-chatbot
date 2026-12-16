from django.shortcuts import render
from . models import Product
from django.core.paginator import Paginator
from django.http import JsonResponse

def index(request):
    return render(request,'index.html')



def list_products(request):
    page=1
    if request.GET:
        page=request.GET.get('page',1)
    product_list=Product.objects.all()
    product_paginator=Paginator(product_list,4)#Paginator(product_list,2) ee kituna list namml paginatoril akiyale aa list paginator avvu,,pinne 2 ennath oru page il athra product kaniknam note page not row 
    page_obj=product_paginator.get_page(page)
    context={'products':page_obj,}
    return render(request,'products.html',context,)


def product_details(request,pk):
    product=Product.objects.get(pk=pk)
    context={
        'product':product    }
    return render(request,'product_details.html',context)

def product_api(request):
    products=Product.objects.filter(
        delete_status=Product.LIVE).values(
            'id',
            'title',
            'price',
            'description'
    )
    return JsonResponse(list(products),safe=False)