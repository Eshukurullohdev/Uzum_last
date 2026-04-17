from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login as auth_login, logout,  get_user_model
from django.contrib import messages

import logging
logger =logging.getLogger(__name__)
User = get_user_model()
# Create your views here.
def register(request):
    if request.method == 'POST':
        email = request.POST.get("email")
        username = request.POST.get("username")
        password = request.POST.get("parol")
        parolni_tasdiqlang = request.POST.get("parolni_tasdiqlang")
        
        if password != parolni_tasdiqlang:
            messages.error(request, "Parol mos emas")
            return redirect("register")
            
        if User.objects.filter(email=email).exists():
            messages.error(request, "Bu email allaqochon royhatan ptgan")
            return redirect("register")
        
        user = User.objects.create_user(email=email, username=username, password=password)
        user.save()
        
        user = authenticate(request, username=username, password=password)

        if user is not None:
            auth_login(request, user)
            messages.success(request, "Siz Tizimdan royhatan otdiz")
            return redirect("home")
        
        messages.error(request, "Authenticationda Nosozlik")
        return redirect('register')
            
        
        
    return render (request, "register.html")

def login(request):
    if request.method == 'POST':
        username = request.POST.get("username")
        password = request.POST.get("password")
        next_url = request.GET.get('next', 'home') # Foydalanuvchini oldingi sahifasiga yo‘naltirish

        if not username:
            logger.warning("Foydalanuvchi Nomi kiritilmadi")
            return render(request, "login.html", {'error': "Iltimos foydalanuvchi nomini kiriting"})
        
        try:
            user = User.objects.get(username=username) # Foydalanuvchini username bo‘yicha tekshirish
            if user.is_superuser: # agar u admin boladigan bolsa
                auth_login(request, user)
                logger.info(f"Superuser {username} tizimga kirdi")
                return redirect(next_url)
            else:
                if not password:
                    logger.warning(f"{username} parolni kiritmadi")
                    return render(request, "login.html", {'error: Iltimos parolni kiriting'})
                user = authenticate(request, username=username, password=password)
                if user:
                    auth_login(request, user)
                    messages.success(request, "Siz Authenticationdan otdingiz")
                    return redirect("/home/")
                else:
                    logger.warning(f"Logging urunushda Xatolik")
                    return render(request, "login.html")
        except User.DoesNotExist:
            logger.warning(f"Foydalanuvchi Topilmadi")
            return render(request,"login.html")
    return render(request, "login.html")


def logouts(request):
    logout(request)
    messages.success(request, "Siz tizimdan Muvafaqiyatli chiqdingi")
    return render(request, "logout.html")