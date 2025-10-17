from django.contrib import admin
from django.urls import path
from books import views
app_name="books"

urlpatterns = [
    path('',views.home,name='home'),
    path('addbooks',views.addbooks,name='addbooks'),
    path('viewbooks',views.viewbooks,name='viewbooks'),
    path('viewdetails/<int:i>',views.viewdetails,name='viewdetails'),
    path('editdetails/<int:i>',views.editdetails,name='editdetails'),
    path('deletedetails/<int:i>',views.deletedetails,name='deletedetails'),

]
