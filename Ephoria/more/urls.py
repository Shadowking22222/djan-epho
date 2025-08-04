from django.urls import path
from . import views
# from django.contrib.auth import views as auth_views

urlpatterns = [
    path('login/', views.login_user, name='login'),
    path('logout/', views.login_out, name='logout'),
    path('register/', views.register, name='register'),
]