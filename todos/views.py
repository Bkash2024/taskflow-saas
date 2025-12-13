from django.shortcuts import render, redirect, get_object_or_404
from .models import Task
from .forms import TaskForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
# This decorator ensures only logged-in users can access this page
@login_required
def task_list(request):
    # 1. Handle Add Task (Standard POST logic)
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.user = request.user
            task.save()
            return redirect('task_list')
    else:
        form = TaskForm()

    # 2. Get All Tasks for this User (The Baseline)
    tasks = Task.objects.filter(user=request.user)

    # 3. SEARCH LOGIC (New!)
    # Check if the user sent a 'q' (query) in the URL
    query = request.GET.get('q') 
    if query:
        # Filter: Title contains query (case-insensitive)
        tasks = tasks.filter(title__icontains=query)

    # 4. SORT LOGIC (New!)
    # Check if the user sent a 'sort' option
    sort_by = request.GET.get('sort')
    
    if sort_by == 'priority':
        # Sort by Priority 
        tasks = tasks.order_by('priority')
    else:
        # Default: Sort by Due Date (soonest first)
        tasks = tasks.order_by('due_date')

    total_tasks = tasks.count()
    completed_tasks = tasks.filter(is_complete=True).count()
    
    if total_tasks > 0:
        progress = int((completed_tasks / total_tasks) * 100)
    else:
        progress = 0

    return render(request, 'todos/task_list.html', {
            'form': form,
            'tasks': tasks,
        # Send these new numbers to the template
            'total_tasks': total_tasks,
            'completed_tasks': completed_tasks,
            'progress': progress,
             })
@login_required
def complete_task(request, task_id):
    # 1. Find the task (Safety: Ensure it belongs to the current user)
    task = get_object_or_404(Task, id=task_id, user=request.user)
    
    # 2. Toggle the status (If True, becomes False. If False, becomes True)
    task.is_complete = not task.is_complete
    task.save()
    
    # 3. Refresh the page
    return redirect('task_list')

@login_required
def delete_task(request, task_id):
    # 1. Find the task
    task = get_object_or_404(Task, id=task_id, user=request.user)
    
    # 2. Delete it from the database
    task.delete()
    
    # 3. Refresh the page
    return redirect('task_list')

def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login') # Send them to login page after signup
    else:
        form = UserCreationForm()
    
    return render(request, 'registration/signup.html', {'form': form})