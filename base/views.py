from django.shortcuts import render, redirect
from .models import *

# Create your views here.
def home(request):
    data = TaskModel.objects.all()
    return render(request, 'home.html', {'data': data})

def add_task(request):
    if request.method == 'POST':
        title = request.POST['title']
        desc = request.POST['desc']

        TaskModel.objects.create(
            title = title,
            desc= desc
        )
        return redirect('home')
    return render(request, 'newTask.html')

def completed(request):
    data = CompletedModel.objects.all()
    return render(request,'completedTasks.html', {'data': data})

def complete_task(request, id):
    completedTask_data = TaskModel.objects.get(id=id)
    CompletedModel.objects.create(
        title = completedTask_data.title,
        desc = completedTask_data.desc
    )
    completedTask_data.delete()
    return redirect(completed)

def delete_task(request, id):
    deletedTasks_data = TaskModel.objects.get(id =id)
    DeletedModels.objects.create(
        title = deletedTasks_data.title,
        desc = deletedTasks_data.desc
    )
    deletedTasks_data.delete()
    return redirect('home')

def deleted(request):
    data = DeletedModels.objects.all()
    return render(request,'deletedTasks.html', {'data': data})

def about(request):
    return render(request, 'about.html')

def update_task(request, id):
    data = TaskModel.objects.get(id= id)
    if request.method == 'POST':
        data.title = request.POST['title']
        data.desc = request.POST['desc']
        data.save()
        return redirect('home')
    return render(request,'updatedTasks.html',{'data':data})

# ------------------------------------------------------ Completed Page ------------------------------------------------------
# Restore a task --> send a completed task to the TaskModel from the CompletedModel
def restore_completed_task(request, id):
    data = CompletedModel.objects.get(id=id)
    TaskModel.objects.create(
        title = data.title,
        desc = data.desc
    )
    data.delete()
    return redirect('home')

def restore_all_completed_tasks(request):
    data = CompletedModel.objects.all()
    for task in data:
        TaskModel.objects.create(
            title = task.title,
            desc = task.desc
        )
        task.delete()
    return redirect('home')

def delete_completed_task(request, id):
    data = CompletedModel.objects.get(id = id)
    DeletedModels.objects.create(
        title = data.title,
        desc = data.desc
    )
    data.delete()
    return redirect('deleted')

def delete_all_completed_tasks(request):
    data = CompletedModel.objects.all()
    for task in data:
        DeletedModels.objects.create(
            title = task.title,
            desc = task.desc
        )
        task.delete()
    return redirect('deleted')

# ------------------------------------------------------ Deleted Page ------------------------------------------------------
# Restore a task --> send a deleted task to the TaskModel from the DeletedModel
def restore_deleted_task(request, id):
    data = DeletedModels.objects.get(id=id)
    TaskModel.objects.create(
        title = data.title,
        desc = data.desc
    )
    data.delete()
    return redirect('home')

# Restore ALL tasks --> send ALL deleted tasks to the TaskModel from the DeletedModel
def restore_all_deleted_task(request):
    data = DeletedModels.objects.all()
    for task in data:
        TaskModel.objects.create(
            title = task.title,
            desc = task.desc
        )
        task.delete()
    return redirect('home')

# Delete (PERMANENTLY) a task --> Deletes a task permanently, removes it from the DeletedModel
def delete_deleted_task(request, id):
    data = DeletedModels.objects.get(id=id)
    data.delete()
    return redirect('deleted')

# Deletes (PERMANENTLY) ALL task --> Deletes ALL tasks permanently, removes it from the DeletedModel
def delete_all_deleted_task(request):
    data = DeletedModels.objects.all().delete()
    return redirect('home')
        

# ------------------------------------------------------ Home Page ------------------------------------------------------
# Mark all tasks as completed --> sends ALL tasks to CompletedModel from TaskModel
def complete_all_tasks(request):
    data = TaskModel.objects.all()
    for task in data:
        CompletedModel.objects.create(
            title = task.title,
            desc = task.desc
        )
        task.delete()
    return redirect('completed')

# Delete ALL tasks --> sends ALL tasks to DeletedModel from TaskModel
def delete_all_tasks(request):
    data = TaskModel.objects.all()
    for task in data:
        DeletedModels.objects.create(
            title = task.title,
            desc = task.desc
        )
        task.delete()
    return redirect('deleted')
