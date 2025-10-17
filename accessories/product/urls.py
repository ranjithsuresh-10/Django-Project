
from django.urls import path

from product import views
from django.conf import settings
from django.conf.urls.static import static

app_name="product"

urlpatterns = [
   path('',views.Home.as_view(),name="home"),
   path('addproduct',views.Addproduct.as_view(),name="product"),
   path('details/<int:i>/',views.Showdetails.as_view(), name='details'),
   path('search',views.Search.as_view(),name='search'),
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
