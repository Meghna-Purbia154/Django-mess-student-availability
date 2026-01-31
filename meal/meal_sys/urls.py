from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),  # homepage
    path('manage-meal/', views.manage_meal, name='manage_meal'),  # manage meal
    path('mark-student/', views.mark_availability, name='mark_student'),  # mark student
]