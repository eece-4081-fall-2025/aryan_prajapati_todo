from django.shortcuts import render

from django.shortcuts import render
from .models import Task

def task_list(request):
    tasks = Task.objects.all()  # Get all tasks from database
    return render(request, 'todo/task_list.html', {'tasks': tasks})

