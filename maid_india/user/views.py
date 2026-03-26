from django.shortcuts import render,redirect
from myadmin.models import *
from django.contrib.auth.models import User
from django.contrib import auth,messages
from django.core.mail import send_mail
from user.models import *

# Create your views here.

def base(request):
    return render(request,('User_Panel/base.html'))

def index(request):
    return render(request,('User_Panel/index.html'))

def about(request):
    return render(request,('User_Panel/about.html'))

def service(request):
    return render(request,('User_Panel/service.html'))

def price(request):
    return render(request,('User_Panel/price.html'))

def search(request):
    return render(request,('User_Panel/search.html'))

def appointment(request):
    return render(request,('User_Panel/appointment.html'))

def contact(request):
    return render(request,('User_Panel/contact.html'))

def team(request):
    return render(request,('User_Panel/team.html'))

def signup(request):
    states=States.objects.all()
    cities=Cities.objects.all()
    area=Area.objects.all()

    context={
    'states':states,
    'cities':cities,
    'area':area
    }

    return render(request,('User_Panel/signup.html'),context)


def register_store(request):
    # auth_user
    fname = request.POST['firstname']
    lname = request.POST['lastname']
    username = request.POST['username']
    email = request.POST['email']
    password = request.POST['password']
    cpassword = request.POST['cpassword']
    gender = request.POST['gender']
    contact = request.POST['contact']
    address = request.POST['address']
    dob = request.POST['dob']
    state_id = request.POST['state_id']
    city_id = request.POST['city_id']
    area_id = request.POST['area_id']


    if not state_id or not city_id or not area_id:
        messages.error(request, "Please select State, City and Area.")
        return redirect('/user/signup')

    if not password:
        messages.error(request, "Password cannot be empty.")
        return redirect('/user/signup')

    if User.objects.filter(username=username).exists():
        messages.error(request, "Username already exists. Please choose another.")
        return redirect('/user/signup')

    if User.objects.filter(email=email).exists():
        messages.error(request, "Email already registered.")
        return redirect('/user/signup')

    if password == cpassword:
        user = User.objects.create_user(first_name=fname,last_name=lname,email=email,username=username,password=password)
        Profile.objects.create(gender=gender,contact=contact,address=address,dob=dob,password=password,
        state_id=state_id,city_id=city_id,area_id=area_id,user_id=user.id)
        messages.success(request, "Registered successfully!")
        return redirect('/user/login')
    else:
        messages.error(request, "Passwords do not match.")
        return redirect('/user/signup')


def login(request):
    return render(request,('User_Panel/login.html'))

def login_check(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = auth.authenticate(username=username, password=password)
        
        if user is None:
            return redirect('/user/login') 
        else:
            auth.login(request,user)
            return redirect('/user/index')
        
def logout(request):

    auth.logout(request)
    return redirect('/user/login')

def feedback(request):
    return render(request,('User_Panel/feedback.html'))

def manage_profile(request):
    return render(request, 'User_Panel/manage_profile.html')

def inquiry(request):
    return render(request,('User_Panel/inquiry.html'))

def Search_Maid(request):
    return render(request,('User_Panel/Search_Maid.html'))

def View_profile_Maid(request):
    return render(request,('User_Panel/View_profile_Maid.html'))

def Change_password(request):
    return render(request,('User_Panel/Change_password.html'))

def change_password_check(request):
    username = request.user.username
    oldpassword = request.POST['old_password']
    newpassword = request.POST['new_password']
    confirm_password = request.POST['confirm_password']

    user = auth.authenticate(username=username, password=oldpassword)

    if newpassword == confirm_password:

        if user is None:
            return redirect('/user/Change_password')
        else:
            user.set_password(newpassword)
            user.save()
            return redirect('/user/index')
    else:
         messages.warning(request,"New Password and Confirm Password Not Match")
         return redirect('/user/Change_password')

def forgot_password(request):
    return render(request,('User_Panel/forgot_password.html'))

def forgot_password_check(request):
    email = request.POST['email']

    if User.objects.filter(email=email).exists():
        user=User.objects.get(email=email)
        profile=Profile.objects.get(user_id=user.id)
        password=profile.password

        subject='Your Forgot Password'
        message='Your Forgot Password: '+ password
        myfrom = 'rochome80@gmail.com'
        to = [email] 

        send_mail(subject,message,myfrom,to)
        return redirect('/user/login')

    else:

        return redirect('/user/forgot_password')