from django.shortcuts import render

# Create your views here.
def show_account(request):
    if request.POST:
        username=request.POST.get('username')
        password=request.POST.get('password')
        email=request.POST.get('email')
        address=request.POST.get('address')
        phone=request.POST.get('phone')


    return render(request,'accounts.html')