from django.urls import path
from . import views



urlpatterns = [
    path('', views.index, name='index'),
    path('hello/<str:name>/', views.indexa, name='indexa'),
    path('doctors/', views.listDoctors, name='listDoctors'),
]