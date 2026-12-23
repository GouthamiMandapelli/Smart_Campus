
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required


# Home Page
def home(request):
    return render(request, 'home.html')


# User Login
def user_login(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')
        role = request.POST.get('role')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            # Admin Login
            if role == 'admin' and user.is_staff:
                login(request, user)
                request.session['role'] = 'admin'
                return redirect('dashboard')

            # Student Login
            elif role == 'student' and not user.is_staff:
                login(request, user)
                request.session['role'] = 'student'
                return redirect('dashboard')

            # Faculty Login
            elif role == 'faculty' and not user.is_staff:
                login(request, user)
                request.session['role'] = 'faculty'
                return redirect('dashboard')

        return render(request, 'login.html', {
            'error': 'Invalid username, password or role. Please check your details.'
        })

    return render(request, 'login.html')


# Dashboard
@login_required
def dashboard(request):
    return render(request, 'dashboard.html', {
        'role': request.session.get('role', 'user')
    })


# Logout
@login_required
def user_logout(request):
    logout(request)
    return redirect('home')
