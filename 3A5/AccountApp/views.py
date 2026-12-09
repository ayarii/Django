from django.http import Http404, HttpResponse
from django.shortcuts import render
from django.views.generic import DetailView, ListView

from AccountApp.models import Doctor

# Create your views here.

def index(request,name):
    return HttpResponse(f"{name} , You're looking to the index page.")
    #return HttpResponse(f"Hello {name}")

def listDoctors(request):
    doctors= Doctor.objects.all()
    return render(request, 'Account/listDoctors.html', {'doctors': doctors})

class ListDoctorView(ListView):
    model=Doctor
    template_name='Account/listeDoctors.html'
    context_object_name ='doctors'

class DoctorDetailView(DetailView):
    model=Doctor
    template_name='Account/doctorDetail.html'
    context_object_name ='doctor' #Nom de la variable disponible dans le template
    def get_object(self, queryset=None):
        try:
            return super().get_object(queryset)
        except Http404:
            return None