from django.contrib import admin
from django.urls import include, path
from .views import *
urlpatterns = [
    path('indexPage/', index, name='indexPage'),
    path('hello/<str:name>/', hello, name='helloPage'),












    path('index/<str:name>/', index, name='indexPage'),
    path('list-doctors/', listDoctors, name='listDoctors'),
    path('list-doctors-class/', ListDoctorView.as_view(), name='listDoctorsClass'),
   path("doctors/<int:pk>/", DoctorDetailView.as_view(), name="doctor-detail"),
]