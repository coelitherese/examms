from django.urls import path
from . import views

urlpatterns = [
    path('list/', views.student_list, name='student-list'),
    path('students/', views.register_user, name='student-register'), 
]