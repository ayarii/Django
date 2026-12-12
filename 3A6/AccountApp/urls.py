from django.contrib import admin
from django.urls import path
from AccountApp.views import *

urlpatterns = [
    path('home/<str:name>/',homePage,name='home'),
    path('listDoctors/',listDoctors,name='listDoctors'),
    path('detailsDoctor/<int:id>/', detailDoctor, name='detailDoctor'),
    path('detailDoctor/<int:pk>/',detailDoctorView.as_view(),name='detailDoctor'),
    path('addDoctor/',addDoctorView.as_view(),name='addDoctor'),
    path('updateDoctor/<int:pk>/',updateDoctorView.as_view(),name='updateDoctor'),
    path('patients/<int:user_id>/rendezvous', MesRdvs.as_view(),name='listeRendezVousByPatient'),

]
