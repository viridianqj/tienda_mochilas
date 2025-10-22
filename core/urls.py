from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),  
    path('mochilas/', views.lista_mochilas, name='lista_mochilas'), 
]