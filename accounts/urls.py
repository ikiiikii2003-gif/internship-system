
from django.contrib.auth import views
from django.urls import path, include
from . import views

urlpatterns = [                       
    path('login/', views.user_login, name='login'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout')
]
