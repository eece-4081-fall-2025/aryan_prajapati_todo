from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from .models import Task

# -------------------------------
# Task List (your existing view)
# -------------------------------
def task_list(request):
    tasks = Task.objects.all()  # Get all tasks from database
    return render(request, 'todo/task_list.html', {'tasks': tasks})

# -------------------------------
# User Registration
# -------------------------------
def register_user(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']
        confirm_password = request.POST['confirm_password']
        if password == confirm_password:
            if User.objects.filter(username=username).exists():
                messages.error(request, "Username already exists")
            else:
                User.objects.create_user(username=username, password=password)
                messages.success(request, "Account created successfully")
                return redirect('login')
        else:
            messages.error(request, "Passwords do not match")
    return render(request, 'todo/register.html')

# -------------------------------
# Login
# -------------------------------
def login_user(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('task_list')
        else:
            messages.error(request, "Invalid credentials")
    return render(request, 'todo/login.html')

# -------------------------------
# Logout
# -------------------------------
def logout_user(request):
    logout(request)
    return redirect('login')

# -------------------------------
# Profile Update
# -------------------------------
def update_profile(request):
    if not request.user.is_authenticated:
        return redirect('login')
    if request.method == "POST":
        username = request.POST['username']
        request.user.username = username
        request.user.save()
        messages.success(request, "Profile updated successfully")
    return render(request, 'todo/update_profile.html')
