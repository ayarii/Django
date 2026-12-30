from django.contrib import admin
from django.urls import path
from AccountApp.views import *
from django.contrib.auth.views import LoginView,LogoutView

urlpatterns = [
    path('home/<str:name>/',homePage,name='home'),
    path('listDoctors/',listDoctors,name='listDoctors'),
    path('detailsDoctor/<int:id>/', detailDoctor, name='detailDoctor'),
    path('detailDoctor/<int:pk>/',detailDoctorView.as_view(),name='detailDoctor'),
    path('addDoctor/',addDoctorView.as_view(),name='addDoctor'),
    path('updateDoctor/<int:pk>/',updateDoctorView.as_view(),name='updateDoctor'),
    path('patients/<int:user_id>/rendezvous', MesRdvs.as_view(),name='listeRendezVousByPatient'),
    #path('login/',loginPage, name='login'),
    path('login/',LoginView.as_view(template_name='Account/login.html'),name='login'),
    path('logout/',LogoutView.as_view(), name='logout'),
    path('register/',register,name="register"),
]
