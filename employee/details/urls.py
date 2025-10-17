from django.urls import path
from . import views
from details import views
from django.conf.urls.static import static
from django.conf import settings


app_name = 'details'

urlpatterns = [
    path('', views.home, name='home'),
    path('adddetails', views.adddetails, name='adddetails'),
    path('viewdetails', views.viewdetails, name='viewdetails'),
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)
