from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('', views.loginn, name="login"),
    path('register/', views.register, name="register"),
    path('home/', views.todo_list, name="home"),
    path('task/', views.task, name="task"),
    # path('', views.todo_list, name="list"),
    path('task/<int:id>/', views.edit_task, name="edit_task"),
    path('delete/<int:id>/',views.delete_task,name="delete_task"),
    path('logout/', views.logout_view, name="logout")
]