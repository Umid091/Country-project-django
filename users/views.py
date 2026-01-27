from typing import reveal_type
from django.utils import timezone

from django.core.mail import send_mail
from django.db.models.fields import return_None
from django.contrib.auth import authenticate, login , logout as auth_logout
from django.contrib import messages
from config.settings import EMAIL_HOST_USER
from .utils import generate_unique_code
from django.conf import settings
from .models import Users ,EmailCode
from django.shortcuts import render, redirect
from django.views import View

class RegisterView(View):
    def get(self,request):
        return render(request ,'auth/register.html')

    def post(self, request):
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        password_confirm = request.POST.get('password_confirm')

        if Users.objects.filter(username=username).exists():
            return render(request, 'auth/register.html', {'error': "Bu username band!"})

        if password != password_confirm:
            return render(request, 'auth/register.html', {'error': "Parollar mos kelmadi!"})

        user = Users.objects.create_user(
            username=username,
            email=email,
            password=password,
            is_active=False
        )

        generated_code = generate_unique_code()


        EmailCode.objects.create(
            user=user,
            code=str(generated_code)
        )

        try:
            send_mail(
                subject="Tasdiqlash kodi",
                message=f"Sizning tasdiqlash kodingiz: {generated_code}",
                from_email=settings.EMAIL_HOST_USER,
                recipient_list=[email],
                fail_silently=False,
            )
        except Exception as e:
            user.delete()
            return render(request, 'auth/register.html', {'error': "Email yuborishda xatolik yuz berdi."})


        request.session.flush()
        request.session['temp_user_email'] = email

        return redirect('verfy_email')

class Verfy_Email(View):
    def get(self, request):
        return render(request, 'auth/verfy_email.html')

    def post(self, request):
        code_input = request.POST.get('code', '').strip()
        email_session = request.session.get('temp_user_email')

        otp = EmailCode.objects.filter(code=code_input, is_activated=False).last()

        if otp:
            user = otp.user

            if timezone.now() <= otp.expires_at:
                user.is_active = True
                user.save()
                otp.is_activated = True
                otp.save()

                request.session.flush()
                messages.success(request, "Email tasdiqlandi!")
                return redirect('login')
            else:
                return render(request, 'auth/verfy_email.html', {'error': "Vaqti o'tgan!"})

        print(f"INPUT: {code_input}")
        print(f"SESSION EMAIL: {email_session}")
        return render(request, 'auth/verfy_email.html', {'error': "Tasdiqlash kodi xato kiritildi!"})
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









