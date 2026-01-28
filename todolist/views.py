from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout as auth_logout
from django.contrib.auth.decorators import login_required
from django.http import Http404
from .models import todo

def loginn(request):
    if request.method=="POST":
        username=request.POST.get('username')
        
        password=request.POST.get('password')
        
        user=authenticate(username= username,password=password)

        if user is not None:
            login(request,user)

            return redirect('home')
        else:
            return render(request, 'login.html', {
                'error': 'Invalid username or password'
            })
    return render(request,'login.html')

def logout_view(request):
    auth_logout(request)
    return redirect('login')

def register(request):
    if request.method=="POST":
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password=request.POST.get('cpassword')
        errors = {}

        if password != confirm_password:
            errors['password'] = "Passwords do not match"

        if User.objects.filter(username=username).exists():
            errors['username'] = 'Username already exists'


        if User.objects.filter(email=email).exists():
            errors['email'] = 'Email already exists'

        if errors:
            return render(request, 'register.html', {'errors': errors})



        myuser=User.objects.create_user(username,email,password)
        myuser.save()
        return redirect('login')
    return render(request,'register.html')

# def home(request):
#     return render(request,'home.html')

@login_required
def task(request):
    if request.method=="POST":
        user=request.user
        tname=request.POST.get('task')
        description=request.POST.get('description')
        eventDate=request.POST.get('eventDate')

        todo.objects.create(
            user=user,
            tname=tname,
            description=description,
            eventDate=eventDate
        )
        return redirect('home')
    
    return render(request,'task.html')

@login_required
def todo_list(request):
    todos = todo.objects.filter(user=request.user).order_by("created_date")
    return render(request, "home.html", {"todos": todos})

@login_required
def edit_task(request,id):
    todo_obj = todo.objects.filter(id=id, user=request.user).first()

    if todo_obj is None:
        raise Http404("Task not found")

    if request.method == "POST":
        todo_obj.tname = request.POST.get("task")
        todo_obj.description = request.POST.get("description")
        todo_obj.eventDate = request.POST.get("eventDate")
        todo_obj.save()
        return redirect("home")
    return render(request,'task.html',{"todo": todo_obj})

@login_required
def delete_task(request,id):
    todo_obj = todo.objects.filter(id=id, user=request.user).first()

    if todo_obj is None:
        raise Http404("Task not found")
    
    todo_obj.delete()

    return redirect("home")

