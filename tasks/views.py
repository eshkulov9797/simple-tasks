from django.http import HttpResponse
from django.shortcuts import render, redirect
from .forms import CreateTask
from .models import TaskModel

# Create your views here.

def list_task(request):
    lists = TaskModel.objects.all()
    context = {
        'lists':lists
    }
    return render(request, 'list-task.html', context)


def create_task(request):
    form = CreateTask(request.POST)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect('tasks:list-task')
    context = {
        'form':form
    }
    return render(request,  'create-task.html', context)