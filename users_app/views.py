from django.shortcuts import render, HttpResponse, redirect
from django.contrib.auth import authenticate, login, logout
from django.urls import reverse
from users_app.models import User
from users_app.forms import UserLoginForm, UserRegisterForm, UserProfileForm
from storeProducts.models import Basket
from django.views.decorators.csrf import csrf_protect
from django.contrib import auth, messages
from django.contrib.auth.decorators import login_required



@csrf_protect
def login_view(request):
    if request.method == 'POST':
        form = UserLoginForm(data=request.POST)
        if form.is_valid():
            username = request.POST.get('username')
            password = request.POST.get('password')
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect(reverse('storeProducts:main'))
            else:
                form.add_error(None, "Неверное имя пользователя или пароль")
    else:
        form = UserLoginForm()
    
    context = {'form': form}
    return render(request, 'users_app/login.html', context)









def register_view(request):
    if request.method == 'POST':
        form = UserRegisterForm(data=request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Поздравляем! Вы успешно зарегистрировались!')
            return redirect(reverse('users_app:login'))
    else:
        form = UserRegisterForm()
    context={'form': form}
    return render(request, 'users_app/register.html', context)


@login_required
def profile_view(request):
    
    if request.method == 'POST':
        form = UserProfileForm(data=request.POST, instance=request.user, files=request.FILES)
        if form.is_valid():
            form.save()
            return redirect(reverse('users_app:profile'))
        else:
            print(form.errors)
    else:
        form = UserProfileForm(instance=request.user)
        
        
    context = {'title': 'Store - Профиль', 
               'form': form,
               'baskets': Basket.objects.filter(user=request.user),
    }
    return render(request, 'users_app/profile.html', context)




def logout_view(request):
    auth.logout(request)
    return redirect(reverse('storeProducts:main'))



