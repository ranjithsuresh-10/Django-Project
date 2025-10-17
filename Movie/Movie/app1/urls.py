from django.urls import path
from app1 import views

app_name = 'app1'
urlpatterns = [
    path('', views.movielist, name="list"),
    path('add', views.add_movie, name="addmovie"),
    path('view/<int:i>', views.viewdetails, name='viewdetails'),
    path('deleted/<int:i>', views.deleted, name='deleted'),
    path('update/<int:i>',views.update,name='update'),
]