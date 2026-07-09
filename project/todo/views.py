from django.shortcuts import  render,redirect
from .models import Task
def home(request):
    data ={
        'tasks':Task.objects.all()
    }
    return render(request, 'home.html', data)

def add_task(request):
    if request.method == 'POST':
        t = Task()
        t.title = request.POST.get('title')
        t.description = request.POST.get('description')
        t.save()

        return redirect('home')
    
    return render(request, 'create_task.html')

def edit_task(request,id):
    t= Task.objects.get(id=id)
    if request.method == 'POST':
        t.title = request.POST.get('title')
        t.description = request.POST.get('description')
        t.save()
        return redirect('home')
    return render(request, 'update.html', {'task': t})

def delete_task(request,id):
    t=Task.objects.get(id=id)
    t.delete()
    return redirect('home')

