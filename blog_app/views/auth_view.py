from django.shortcuts import redirect, render
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from django.contrib import messages


# Create your views here.

def renderRegisterForm(request):
    if(request.method=='POST'):
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        print(f"Username: {username}, Email: {email}, Password: {password}")

        user = User.objects.create_user(username=username,email=email,password=password)
        user.set_password(password)
        user.save()
        return render(request,'auth/login.html')
   
    else:
        return render(request,'auth/register.html')

def renderLoginForm(request):
    if(request.method=='POST'):
        email = request.POST['email']
        password = request.POST['password']
        print(f"Email: {email}, Password: {password}")

        user = authenticate(email=email, password=password)
        if user is not None:
            return redirect('/')

        else:
            messages.error(request, 'Invalid email or password.')
            return render(request, 'auth/login.html')
        
        

    else:
        return render(request,'auth/login.html')