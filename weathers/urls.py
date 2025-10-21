from django.urls import path
from . import views

urlpatterns = [
    
    path('', views.index, name='index'),
    path('delete/<int:city_id>/', views.delete_weather, name='delete_weather'),
    path('main/', views.main, name='main'),
]


