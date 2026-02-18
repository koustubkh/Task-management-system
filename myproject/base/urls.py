from django.urls import path
from . import views
urlpatterns = [
    path('',views.home,name='home'),
    path('task_list/',views.task_list,name='task_list'),
    path('update_task/<int:pk>/',views.update_task,name='update_task'),
    path('delete_task/<int:pk>/',views.delete_task,name='delete_task'),
]