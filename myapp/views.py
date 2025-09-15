from django.shortcuts import render, redirect
from .models import Task
from .forms import TaskForm

def task_list(request):
    tasks = Task.objects.all() #Retrieve all the tasks
    
    if request.method == 'POST':  #handle form submission
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('task_list') #Redirect to avoid duplicate submissions
    else:
     form = TaskForm()

#Pass tasks and the form to the template
    return render(request, 'task_list.html', {'tasks':tasks, 'form':form})
    