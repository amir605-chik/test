from django.urls import path
from .views import task_list, create_task, complete_task, delete_task

urlpatterns = [
    path('', task_list),
    path('create/', create_task),
    path('complete/<int:pk>/', complete_task),
    path('delete/<int:pk>/', delete_task),
]
