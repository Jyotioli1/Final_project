from django.shortcuts import render, redirect
from django.http import HttpResponse

# Create your views here.
from django.contrib.auth import authenticate, login, logout
from.models import CustomUser, PasswordResetRequest
from django.utils import timezone
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from django.utils.crypto import get_random_string

#Create your views here.
def signup_views(request):
    if request.method == 'POST':
        first_name = request.POST['first_name']
        last_name = request.POST['last_name']
        email = request.POST['email']
        password = request.POST['password']
        role = request.POST.get('role') #get role from the form(client, stock or admin)

        # New user creations
        user = CustomUser.objects.create_user(
            username=email,
            email=email,
            first_name=first_name,
            last_name=last_name,
            password=password,
        )

        # assign the appropriate role
        if role == 'client':
            user.is_client = True
        elif role == 'stock':
            user.is_stock = True
        elif role == 'admin':
            user.is_admin = True

        user.save() #Saving the user with the assigned role
        login(request, user)
        messages.success(request, 'Signup successful !')
        return redirect('login') 
    return render(request, 'auth/signup.html')

# login process
def login_view(request):
    if request.method == 'POST':
        email = request.POST['email']
        password = request.POST['password']

        user = authenticate(request, username=email, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, 'Login successful !')
            # redirect user based on their role
            if user.is_admin:
                return redirect('invent_dashboard')
            elif user.is_stock:
                return redirect('medicine_dashboard')
            elif user.is_client:
                return redirect('stock_dashboard')
        else:
            messages.error(request, 'Invalid user in our system')
            return redirect('login')
    return render(request, 'auth/login.html')
    
#method to forget password
def forget_password_view(request):
    if request.method == 'POST':
        email = request.POST['email']
        user = CustomUser.objects.filter(email=email).first()

        if user:
            token = get_random_string(32)
            reset_request = PasswordResetRequest.object.create(user=user, email=email, token=token)
            reset_request.send_reset_email()
            messages.success(request, 'Reset link sent to your email')
        else:
            messages.error(request, 'Email not found')
    return render(request, 'auth/forget.html') #render forget password template

def reset_password_views(request, token):
    reset_request = PasswordResetRequest.objects.filter(token=token).first()

    if not reset_request or not reset_request.is_valid():
        messages.error(request, 'Invalid or Expired reset Link')
        return redirect('index')
    if request.method == 'POST':
        new_password = request.POST['new_password']
        reset_request.user.set_password(new_password)
        reset_request.user.save()
        messages.success(request, 'password reset successful')
        return redirect('login')
    return render(request, 'auth/reset.html', {'token':token})

# to logout 
def logout_view(request):
    logout(request, 'Logout successful')
    return redirect('index')
