from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import CustomUser


# =========================
# Register View
# =========================

def register_view(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        role = request.POST.get('role')

        # Password Match Check

        if password != confirm_password:

            messages.error(
                request,
                'Passwords do not match'
            )

            return redirect('register')

        # Username Check

        if CustomUser.objects.filter(
            username=username
        ).exists():

            messages.error(
                request,
                'Username already exists'
            )

            return redirect('register')

        # Email Check

        if CustomUser.objects.filter(
            email=email
        ).exists():

            messages.error(
                request,
                'Email already exists'
            )

            return redirect('register')

        # Create User

        user = CustomUser.objects.create_user(

            username=username,

            email=email,

            password=password,

            role=role

        )

        user.save()

        # Success Message

        messages.success(
            request,
            'Account created successfully'
        )

        # Auto Login

        login(request, user)

        # Role Based Redirect

        if user.role == 'ADMIN':
            return redirect('admin_dashboard')

        elif user.role == 'TEACHER':
            return redirect('teacher_dashboard')

        elif user.role == 'STUDENT':
            return redirect('student_dashboard')

    return render(
        request,
        'accounts/register.html'
    )
# =========================
# Login View
# =========================

def login_view(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            messages.success(request, 'Login Successful')

            # Role Based Redirect

            if user.role == 'ADMIN':
                return redirect('admin_dashboard')

            elif user.role == 'TEACHER':
                return redirect('teacher_dashboard')

            elif user.role == 'STUDENT':
                return redirect('student_dashboard')

        else:
            messages.error(request, 'Invalid Username or Password')

    return render(request, 'login.html')


# =========================
# Logout View
# =========================

@login_required
def logout_view(request):

    logout(request)

    messages.success(request, 'Logout Successful')

    return redirect('login')


# =========================
# Profile View
# =========================

@login_required
def profile_view(request):

    user = request.user

    if request.method == 'POST':

        user.username = request.POST.get('username')
        user.email = request.POST.get('email')
        user.first_name = request.POST.get('first_name')
        user.last_name = request.POST.get('last_name')
        user.role = request.POST.get('role')

        # Profile Picture Upload
        if request.FILES.get('profile_pic'):
            user.profile_pic = request.FILES.get('profile_pic')

        user.save()

        messages.success(request, 'Profile Updated Successfully')

        return redirect('profile')

    context = {
        'user': user
    }

    return render(request, 'account.html', context)


# =========================
# Admin Dashboard
# =========================

@login_required
def admin_dashboard(request):

    context = {
        'total_users': CustomUser.objects.count(),
        'total_students': CustomUser.objects.filter(role='STUDENT').count(),
        'total_teachers': CustomUser.objects.filter(role='TEACHER').count(),
    }

    return render(request, 'admin_dashboard.html', context)


# =========================
# Teacher Dashboard
# =========================

@login_required
def teacher_dashboard(request):

    return render(request, 'teacher_dashboard.html')


# =========================
# Student Dashboard
# =========================

@login_required
def student_dashboard(request):

    return render(request, 'student_dashboard.html')