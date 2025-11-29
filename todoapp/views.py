from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Task

def addTask(request):
    task = request.POST['task']
    Task.objects.create(task=task)
    return redirect('home')

def mark_as_done(request, pk):
    task = Task.objects.get(pk=pk)
    task.is_completed = True
    task.save()
    return redirect('home')

def mark_as_undone(request, pk):
    task = Task.objects.get(pk=pk)
    task.is_completed = False
    task.save()
    return redirect('home')

def editTask(request, pk):
    get_task = Task.objects.get(pk=pk)
    if request.method == 'POST':
        newtask = request.POST['task']
        get_task.task = newtask
        get_task.save()
        return redirect('home')

    else:
        context = {
            'get_task': get_task,
        }
        return render(request, 'edit_task.html', context)


def deleteTask(request, pk):
    task = Task.objects.get(pk=pk)
    task.delete()
    return redirect('home')
