from django.contrib import admin
from django.urls import path
from books import views
app_name="books"

# from books import views

urlpatterns = [
    path('', views.Home.as_view(), name='home'),
    path('addbooks',views.Addbooks.as_view(),name='addbooks'),
    path('viewbooks',views.Viewbooks.as_view(),name='viewbooks'),
    path('viewdetails/<int:i>',views.Viewdetails.as_view(),name='viewdetails'),
    path('editdetails/<int:i>',views.Editdetails.as_view(),name='editdetails'),
    path('deletedetails/<int:i>',views.Deletedetails.as_view(),name='deletedetails'),
    path('search',views.Search.as_view(),name='search'),


]
