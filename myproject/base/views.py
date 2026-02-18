from django.shortcuts import render,redirect,get_object_or_404
from .forms import TaskForm
from .models import Task
from django.contrib import messages
from django.db.models import Q

# Create your views here.
def home(request):
    form = TaskForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request,'Task created successfully 👌')
        return redirect('task_list')
    return render(request,'home.html',{'form':form})

def task_list(request):
    search = request.GET.get('q')
    if search:
        data = Task.objects.filter(
                Q(title__icontains = search) |
                Q(description__icontains = search) |
                Q(priority__icontains = search) |
                Q(estimated_hours__icontains = search) |
                Q(progress__icontains = search) 
        )
    else:
        data = Task.objects.all()
    return render(request,'task_list.html',{'data':data})

def update_task(request,pk):
    data = get_object_or_404(Task,id=pk)
    form = TaskForm(request.POST or None,instance=data)
    if form.is_valid():
        form.save()
        messages.success(request,'Task updated successfully 👌')
        return redirect('task_list')
    return render(request,'update_task.html',{'form':form})


def delete_task(request,pk):
    data = get_object_or_404(Task,id=pk)
    if request.method == 'POST':
        data.delete()
        messages.success(request,'Task deleted successfully 👌')
        return redirect('task_list')
    return render(request,'delete_task.html',{'data':data})



