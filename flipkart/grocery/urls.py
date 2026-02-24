from django.urls import path
from grocery import views 

urlpatterns = [
    path('', views.home),
    path('blueberry/', views.blueberry),
    path('mango/', views.mango),
    path('contectus/', views.contectus),
    path('aboutus/', views.aboutus),
]

