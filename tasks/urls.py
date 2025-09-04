from django.urls import path
from .views import list_task, create_task
app_name = 'tasks'
urlpatterns = [
    path('', list_task,name='list-task'),
    path('create/', create_task,name='create-task'),
]