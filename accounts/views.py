from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .forms import StudentRegistrationForm
from .models import CustomUser

def register_view(request):
    if request.method == 'POST':
        form = StudentRegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Registration successful! You can now login.")
            return redirect('login')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f"{field.replace('_', ' ').capitalize()}: {error}")
    else:
        form = StudentRegistrationForm()
    return render(request, 'register.html', {'form': form})

def login_view(request):
    if request.user.is_authenticated:
        return redirect('welcome')
        
    if request.method == 'POST':
        identifier = request.POST.get('username') # This can be username or email
        password = request.POST.get('password')
        
        if not identifier or not password:
            messages.error(request, "Please fill in all fields.")
            return render(request, 'login.html')

        # Try to find user by username or email
        user = CustomUser.objects.filter(username=identifier).first()
        if not user:
            user = CustomUser.objects.filter(email=identifier).first()
            
        if user:
            auth_user = authenticate(request, username=user.username, password=password)
            if auth_user:
                login(request, auth_user)
                return redirect('welcome')
            else:
                messages.error(request, "Invalid Password")
        else:
            messages.error(request, "User not found")
            
    return render(request, 'login.html')

@login_required
def welcome_view(request):
    return render(request, 'welcome.html', {'user': request.user})

def logout_view(request):
    logout(request)
    return redirect('login')
