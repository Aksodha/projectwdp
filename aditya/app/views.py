from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from .models import Booking

# Create your views here.

def index(request): 
    return render(request,'index.html') 
 
def about(request): 
    return render(request,'about.html')

 
def booking(request): 
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        datetime_value = request.POST.get('datetime', '').strip()
        people = request.POST.get('people', '1')
        message_text = request.POST.get('message', '').strip()

        if not name or not email or not datetime_value:
            messages.error(request, 'Please fill out Name, Email, and Date & Time.')
        else:
            try:
                people_count = int(people)
            except ValueError:
                people_count = 1

            Booking.objects.create(
                name=name,
                email=email,
                datetime=datetime_value,
                people=people_count,
                message=message_text,
            )
            messages.success(request, 'Your table has been booked. We will contact you soon!')
            return redirect('booking')

    return render(request,'booking.html') 
 
def menu(request): 
    return render(request,'menu.html') 
 
def service(request): 
    return render(request,'service.html') 
 
def contact(request): 
    return render(request,'contact.html')

def team(request): 
    return render(request,'team.html')

def login_view(request):
    if request.user.is_authenticated:
        return redirect('index')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {user.username}!')
            return redirect('index')
        else:
            messages.error(request, 'Invalid username or password.')
    
    return render(request, 'login.html')

def register_view(request):
    if request.user.is_authenticated:
        return redirect('index')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        password2 = request.POST.get('password2')
        
        if password != password2:
            messages.error(request, 'Passwords do not match.')
        elif User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists.')
        elif User.objects.filter(email=email).exists():
            messages.error(request, 'Email already exists.')
        else:
            user = User.objects.create_user(username=username, email=email, password=password)
            messages.success(request, 'Account created successfully! Please login.')
            return redirect('login')
    
    return render(request, 'register.html')

def logout_view(request):
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('index')
