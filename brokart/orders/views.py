from django.shortcuts import render,redirect
from .models import Order,OrderedItem
from products.models import Product
from django.contrib import messages
from django.contrib.auth.decorators import login_required

# Create your views here.
def cart(request):
    user=request.user
    customer=user.customer_profile
    cart_obj,created=Order.objects.get_or_create(
            owner=customer,
            order_status=Order.CART_STAGE
            )
    context={'cart':cart_obj}
    return render(request,'cart.html',context)


def addtocart(request):
    if request.POST:
        try:
            user=request.user
            customer=user.customer_profile

            quantity = int(request.POST.get('quantity', 1))
            product_id=request.POST.get('product_id')
            cart_obj,created=Order.objects.get_or_create(
                owner=customer,
                order_status=Order.CART_STAGE
            )
            product=Product.objects.get(pk=product_id)
            ordered_item,created=OrderedItem.objects.get_or_create(
                product=product,
                owner=cart_obj,
            
            )
            if created:
                ordered_item.quantity=quantity
                ordered_item.save()
            else:
                ordered_item.quantity=ordered_item.quantity+quantity
                ordered_item.save()
            return redirect('cart')
        except Exception as e:
            return render(request,'accounts.html')
    
def remove(request,pk):
    item=OrderedItem.objects.get(pk=pk)
    if item:
        item.delete()
    return redirect('cart')

def checkout(request):
    if request.POST:
        try:
            user=request.user
            customer=user.customer_profile
            
            total= float(request.POST.get('total'))
            order_obj=Order.objects.get(
                owner=customer,
                order_status=Order.CART_STAGE
            )
            if order_obj:
                order_obj.order_status=Order.ORDER_CONFORMED
                order_obj.total_price=total
                order_obj.save()
                status_msg="Your Order Is Conformed"
                messages.success(request,status_msg)
            else:
                status_msg="NO Items In Cart"
                messages.error(request,status_msg)
        except Exception as e:
            
                print("ACTUAL ERROR:", e)
                messages.error(request, str(e))
    return render(request,'checkout.html')


@login_required(login_url='account')
def order(request):
    user=request.user
    customer=user.customer_profile
    all_order=Order.objects.filter(owner=customer).exclude(order_status=Order.CART_STAGE)
    context={'orders':all_order}
    return render(request,'order.html',context)




        
