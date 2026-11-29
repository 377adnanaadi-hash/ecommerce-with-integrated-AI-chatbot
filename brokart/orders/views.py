from django.shortcuts import render,redirect
from products.models import Product


# Create your views here.

def addtocart(request, pk):

    product = Product.objects.get(pk=pk)

    quantity = int(request.POST.get('quantity', 1))

    cart = request.session.get('cart', {})

    product_id = str(pk)

    if product_id in cart:
        cart[product_id] += quantity
    else:
        cart[product_id] = quantity

    request.session['cart'] = cart

    return redirect('cart')

def cart(request):

    cart = request.session.get('cart', {})

    products = Product.objects.filter(id__in=cart.keys())

    cart_items = []
    grand_total=0

    for product in products:
        quantity = cart[str(product.id)]

        total = product.price * quantity
        grand_total += total

        cart_items.append({
            'product': product,
            'quantity': quantity,
            'total': total,
            
        })

    context = {
        'cart_items': cart_items,
        'grand_total':grand_total
    }

    return render(request, 'cart.html', context)
def remove(request,pk):
    cart = request.session.get('cart', {})
    product_id = str(pk)
    if product_id in cart:
        del cart[product_id]
    request.session['cart'] = cart

    return redirect('cart')
        
