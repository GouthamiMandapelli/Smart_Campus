
from django.urls import path
from . import views

urlpatterns = [

    # Home Page
    path('', views.home, name='home'),

    # Login Page
    path('login/', views.user_login, name='login'),

    # Dashboard Page
    path('dashboard/', views.dashboard, name='dashboard'),

    # Logout
    path('logout/', views.user_logout, name='logout'),

]
