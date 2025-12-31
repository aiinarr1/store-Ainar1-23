from django.urls import path 
from users_app.views import login_view, register_view, logout_view, profile_view

app_name = 'users_app'

urlpatterns = [ 
    path('login/', login_view, name='login'), 
    path('register/', register_view, name='register'), 
    path('logout/', logout_view, name='logout'),
    path('profile/', profile_view, name='profile'),
    
]      