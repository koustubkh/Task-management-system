from django.shortcuts import render,redirect
from django.contrib.auth import authenticate, login, logout, update_session_auth_hash
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.decorators import login_required
# Create your views here.

def signup(request):
    if request.user.is_authenticated:
        messages.error(request,'User already exist')
        return redirect('profile')

    if request.method == 'POST':
        first_name = request.POST['first_name']
        last_name = request.POST['last_name']
        email = request.POST['email']
        username = request.POST['username']
        password = request.POST['password']

        if User.objects.filter(username = username).exists():
            messages.error(request,'Username already exists')
            return redirect('signup')
        
        if User.objects.filter(password = password).exists():
            messages.error(request,'password already exists')
            return redirect('signin')


        User.objects.create_user(
            first_name = first_name,
            last_name = last_name,
            email = email,
            username = username,
            password = password
        )
        messages.success(request,'user created successfully..👌')
        
        return redirect('signin')
    return render(request,'signup.html')

def signin(request):
    if request.user.is_authenticated:
        messages.success(request,'User already logged in')
        return redirect('profile')
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request,
                     username = username,
                     password = password
                     )
        if user:
            login(request,user)
            messages.success(request,'login successfull.....👍👍')
            return redirect('profile')
        else:
            messages.error(request,'Inavalid credientials....👎👎')
            return redirect('signin')
    return render(request,'signin.html')

def profile(request):
    return render(request,'profile.html',{'koustubh':request.user})

@login_required(login_url='signin')
def signout(request):
    logout(request)
    messages.success(request,'logged out successfully....👍')
    return redirect('signin')

@login_required(login_url='signin')
def update_profile(request):
    user = request.user
    if request.method == 'POST':
        user.first_name = request.POST['first_name']
        user.last_name = request.POST['last_name']
        user.email = request.POST['email']
        user.username = request.POST['username']
        user.save()
        messages.success(request,'Updated successfully....👍')
        return redirect('profile')
    return render(request,'update_profile.html')

@login_required(login_url='signin')
def update_password(request):
    user = request.user
    if request.method == 'POST':
        old_password = request.POST['old_password']
        new_password = request.POST['new_password']
        confirm_password = request.POST['confirm_password']

        if not user.check_password(old_password):
            messages.error(request,'Old password doesnt matchs')
            return redirect('update_password')
        
        elif new_password != confirm_password:
            messages.error(request,'New password doesnt matchs with Confirm password')
            return redirect('update_password')
        else:
            user.set_password(new_password)
            user.save()
            update_session_auth_hash(request,request.user)
            messages.success(request,'Password update successfully....👍')
            return redirect('profile')

    return render(request,'update_password.html')