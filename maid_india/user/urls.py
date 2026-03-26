"""
URL configuration for maid_india project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path , include
from user import views

urlpatterns = [
    path('base',views.base,name="base"),
    path('about',views.about,name="about"),
    path('service',views.service,name="service"),
    path('price',views.price,name='price'),
    path('search',views.search,name="search"),
    path('appointment',views.appointment,name="appointment"),
    path('contact',views.contact,name="contact"),
    path('team',views.team,name="team"),
    path('index',views.index,name="index"),
    path('signup',views.signup,name="signup"),
    path('login',views.login,name="login"),
    path('login_check',views.login_check,name="login_check"),
    path('logout',views.logout,name="logout"),
    path('feedback',views.feedback,name="feedback"),
    path('manage_profile',views.manage_profile,name="manage_profile"),
    path('inquiry',views.inquiry,name="inquiry"),
    path('Search_Maid',views.Search_Maid,name="Search_Maid"),
    path('View_profile_Maid',views.View_profile_Maid,name="View_profile_Maid"),
    path('register_store',views.register_store,name='register_store'),
    path('Change_password',views.Change_password,name='Change_password'),
    path('change_password_check',views.change_password_check,name='change_password_check'),
    path('forgot_password',views.forgot_password,name='forgot_password'),
    path('forgot_password_check',views.forgot_password_check,name='forgot_password_check')
   
]
