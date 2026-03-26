from django.shortcuts import render ,redirect
from myadmin.models import *
from django.contrib import auth,messages
from django.contrib.auth.models import User
from user.models import *

# Create your views here.
# def base(request):
#     return render(request,('Admin_Panel/base.html'))


def base(request):
    if request.user.is_superuser:
        return render(request, 'Admin_Panel/base.html')
    else:
        return redirect('login')

def home(request):
    return render(request,('Admin_Panel/home.html'))

def login(request):
    return render(request,('Admin_Panel/login.html'))

def login_check(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = auth.authenticate(username=username, password=password)
        
        if user is None:
            return redirect('/myadmin/login') 
        else:
            auth.login(request,user)
            return redirect('/myadmin/base')

def logout(request):
    auth.logout(request)
    return redirect('/myadmin/login')

def forms(request):
    return render(request,('Admin_Panel/forms.html'))

def table(request):
    return render(request,('Admin_Panel/table.html'))

def blankpage(request):
    return render(request,('Admin_Panel/blankpage.html'))

def button(request):
    return render(request,('Admin_Panel/button.html'))

def dropdown(request):
    return render(request,('Admin_Panel/dropdown.html'))

def typography(request):
    return render(request,('Admin_Panel/typography.html'))

def state_form(request):
    return render(request,('Admin_Panel/state_form.html'))

def add_state(request):
    state_name=request.POST['state_name']

    States.objects.create(
        state_name=state_name
    )

    messages.success(request, "State added successfully!")

    return redirect('/myadmin/state_form')

def read_state(request):
    states=States.objects.all()
    context={'states':states}
    return render(request,('Admin_Panel/read_state.html'),context)

def delete_state(request,id):
    state=States.objects.get(pk=id)
    state.delete()
    return redirect('/myadmin/read_state')

def edit_state(request,id):
    state=States.objects.get(pk=id)
    context={'state':state}
    return render(request,('Admin_Panel/edit_state.html'),context)

def update_state(request,id):
    state_name=request.POST['state_name']

    data={
        'state_name':state_name
    }

    States.objects.update_or_create(pk=id,defaults=data)

    return redirect('/myadmin/read_state')

def city_form(request):
    states=States.objects.all()
    context={'states':states}
    return render(request,('Admin_Panel/city_form.html'),context)

def add_city(request):
    city_name=request.POST['city_name']
    state_id=request.POST['state_id']

    Cities.objects.create(
        city_name=city_name,
        state_id=state_id
    )

    messages.success(request, "city added successfully!")
    
    return redirect('/myadmin/city_form')

def read_city(request):
    cities=Cities.objects.all()
    context={'cities':cities}
    return render(request,('Admin_Panel/read_city.html'),context)

def delete_city(request,id):
    city=Cities.objects.get(pk=id)
    city.delete()
    return redirect('/myadmin/read_city')

def edit_city(request,id):
    city=Cities.objects.get(pk=id)
    states=States.objects.all()
    context={'city':city,'states':states}
    return render(request,('Admin_Panel/edit_city.html'),context)

def update_city(request,id):
    city_name=request.POST['city_name']
    state_id=request.POST['state_id']

    data={
        'city_name':city_name,
        'state_id':state_id
    }

    Cities.objects.update_or_create(pk=id,defaults=data)

    return redirect('/myadmin/read_city')

def area_form(request):
    cities=Cities.objects.all()
    context={'cities':cities}
    return render(request,('Admin_Panel/area_form.html'),context)

def add_area(request):
    area_name=request.POST['area_name']
    city_id=request.POST['city_id']

    Area.objects.create(
        area_name=area_name,
        city_id=city_id
    )

    messages.success(request, "Area added successfully!")

    return redirect("/myadmin/area_form")

def read_area(request):
    area=Area.objects.all()
    context={'area':area}
    return render(request,('Admin_Panel/read_area.html'),context)

def delete_area(request,id):
    area=Area.objects.get(pk=id)
    area.delete()
    return redirect('/myadmin/read_area')

def edit_area(request,id):
    area=Area.objects.get(pk=id)
    cities=Cities.objects.all()
    context={'area':area,'cities':cities}
    return render(request,('Admin_Panel/edit_area.html'),context)

def update_area(request,id):
    area_name=request.POST['area_name']
    city_id=request.POST['city_id']

    data={
        'area_name':area_name,
        'city_id':city_id
    }

    Area.objects.update_or_create(pk=id,defaults=data)

    return redirect('/myadmin/read_area')

def View_User(request):
    users = Profile.objects.all()
    context = {'users': users}
    return render(request, 'Admin_Panel/View_User.html', context)

def User_Detail(request,id):
    user = Profile.objects.get(pk=id)
    context = {'user':user}
    return render(request,'Admin_Panel/User_Detail.html',context)

def delete_user(request,id):
    user=User.objects.get(pk=id)
    user.delete()
    return redirect('/myadmin/View_User')



