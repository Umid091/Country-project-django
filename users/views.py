from typing import reveal_type

from django.db.models.fields import return_None
from django.contrib.auth import authenticate, login , logout as auth_logout
from django.contrib import messages


from .models import Users
from django.shortcuts import render, redirect

from django.views import View

class RegisterView(View):
    def get(self,request):
        return render(request ,'auth/register.html')

    def post(self,request):
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        password_confirm = request.POST.get('password_confirm')
        if Users.objects.filter(username=username).exists():
            return render(request,'auth/register.html',{'error': "BU username band"})


        if password!=password_confirm:
            return render(request, 'auth/register.html' ,{'error':'parollar mos emas'})

        user=Users.objects.create(
            username=username,
            email=email
        )
        user.set_password(password)
        user.save()
        return redirect('login')



class LoginView(View):
    def get(self,request):
        return render(request,'auth/login.html')

    def post(self,request):
        username=request.POST['username']
        password=request.POST['password']

        user=authenticate(request,username=username,password=password)

        if user is not None :
            login(request,user)
            messages.success(request, f"Xush kelibsiz, {username}! Siz muvaffaqiyatli tizimga kirdingiz.")
            return redirect('index')
        else:
            return render(request, 'auth/login.html', {'error': "Username yoki parol xato.", })


def logout_view(request):
    auth_logout(request)
    return redirect('login')











