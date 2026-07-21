from django.shortcuts import render

# Create your views here.
from django.contrib import messages
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import TaskForm
from .models import Task


def home(request):
    return render(request, "TodoApp/home.html")


def task_list(request):
    tasks = Task.objects.all()

    context = {
        "tasks": tasks,
    }

    return render(request, "TodoApp/task_list.html", context)


def task_detail(request, pk):
    task = get_object_or_404(Task, pk=pk)

    context = {
        "task": task,
    }

    return render(request, "TodoApp/task_detail.html", context)


def task_create(request):
    if request.method == "POST":
        form = TaskForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, "Task created successfully.")
            return redirect("task_list")
    else:
        form = TaskForm()

    context = {
        "form": form,
    }

    return render(request, "TodoApp/task_form.html", context)


def task_update(request, pk):
    task = get_object_or_404(Task, pk=pk)

    if request.method == "POST":
        form = TaskForm(request.POST, instance=task)

        if form.is_valid():
            form.save()
            messages.success(request, "Task updated successfully.")
            return redirect("task_detail", pk=task.pk)
    else:
        form = TaskForm(instance=task)

    context = {
        "form": form,
    }

    return render(request, "TodoApp/task_form.html", context)


def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk)

    if request.method == "POST":
        task.delete()
        messages.success(request, "Task deleted successfully.")
        return redirect("task_list")

    context = {
        "task": task,
    }

    return render(request, "TodoApp/task_confirm_delete.html", context)


def search(request):
    query = request.GET.get("q", "")
    tasks = Task.objects.none()

    if query:
        tasks = Task.objects.filter(
            Q(title__icontains=query) |
            Q(description__icontains=query)
        )

    context = {
        "query": query,
        "tasks": tasks,
    }

    return render(request, "TodoApp/search.html", context)