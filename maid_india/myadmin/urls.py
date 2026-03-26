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
from myadmin import views

urlpatterns = [
   path('base', views.base, name='base'),
   path('home', views.home, name='home'),
   path('login',views.login,name='login'),
   path('login_check',views.login_check,name="login_check"),
   path('logout',views.logout,name="logout"),
   path('forms',views.forms,name='forms'),
   path('table',views.table,name='table'),
   path('blankpage',views.blankpage,name='blankpage'),
   path('button',views.button,name='button'),
   path('dropdown',views.dropdown,name='dropdown'),
   path('typography',views.typography,name='typography'),
   path('state_form',views.state_form,name='state_form'),
   path('add_state',views.add_state,name='add_state'),
   path('read_state',views.read_state,name='read_state'),
   path('delete_state/<int:id>',views.delete_state,name='delete_state'),
   path('edit_state/<int:id>',views.edit_state,name='edit_state'),
   path('update_state/<int:id>',views.update_state,name='update_state'),
   path('city_form',views.city_form,name='city_form'),
   path('add_city',views.add_city,name='add_city'),
   path('read_city',views.read_city,name='read_city'),
   path('delete_city/<int:id>',views.delete_city,name='delete_city'),
   path('edit_city/<int:id>',views.edit_city,name='edit_city'),
   path('update_city/<int:id>',views.update_city,name='update_city'),
   path('area_form',views.area_form,name='area_form'),
   path('add_area',views.add_area,name='add_area'),
   path('read_area',views.read_area,name='read_area'),
   path('delete_area/<int:id>',views.delete_area,name='delete_area'),
   path('edit_area/<int:id>',views.edit_area,name='edit_area'),
   path('update_area/<int:id>',views.update_area,name='update_area'),
   path('View_User',views.View_User,name='View_User'),
   path('User_Detail/<int:id>',views.User_Detail,name='User_Detail'),
   path('delete_user/<int:id>',views.delete_user,name='delete_user')
]
