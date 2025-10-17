from django.contrib import admin
from django.urls import path
from users import views
from .views import Userlogin, Userlogout

app_name="users"
urlpatterns = [
    path('register',views.Register.as_view(),name="register"),
    path('login/', Userlogin.as_view(), name='login'),
    path('logout/', Userlogout.as_view(), name='logout'),
]