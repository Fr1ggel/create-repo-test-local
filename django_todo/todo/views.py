from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect, get_object_or_404
from .models import Task

def count_open_tasks():
    return Task.objects.filter(completed=False).count()

def task_list(request):
    tasks = Task.objects.all()
    open_count = count_open_tasks()  # Algorithmusaufruf
    return render(request, "task_list.html", {"tasks": tasks, "open_count": open_count})

def add_task(request):
    if request.method == "POST":
        title = request.POST.get("title")
        if title:
            Task.objects.create(title=title)
        return redirect("task_list")
    return render(request, "add_task.html")

def task_detail(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    return render(request, "task_detail.html", {"task": task})

def toggle_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    task.completed = not task.completed   # Status umschalten
    task.save()
    return redirect("task_list")