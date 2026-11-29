from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
from .models import Customer
from django.contrib import messages

# Create your views here.
def sign_out(request):
    logout(request)
    return redirect('index')

def show_account(request):
    context={}
    if request.POST and 'submitted' in request.POST:
        context['submitted']=True    
        try:
            username = request.POST.get('username')
            password = request.POST.get('password')
            email = request.POST.get('email')
            address = request.POST.get('address')
            phone = request.POST.get('phone')

            # Creating user account
            user = User.objects.create_user(
                username=username,
                password=password,
                email=email
            )

            # Creating customer account
            customer = Customer.objects.create(
                user=user,
                phone=phone,
                address=address
            )

            error_message="registration completed successfully"
            messages.success(request,error_message)


        except Exception as e:
            error_message="Duplicate username or invalid input"
            messages.error(request,error_message)

    if request.POST and 'login' in request.POST:
        context['submitted']=False
        username=request.POST.get('username')
        password=request.POST.get('password')
        user=authenticate(username=username,password=password)
        if user:
            login(request,user)
            return redirect('index')
        else:
            messages.error(request,"invalid  user credentials")      

    return render(request, 'accounts.html',context)
