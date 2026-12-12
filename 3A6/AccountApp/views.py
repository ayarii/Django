from django.http import Http404, HttpResponse, request
from django.shortcuts import get_object_or_404, render
from django.urls import reverse_lazy
from django.views.generic import CreateView, DetailView, ListView, UpdateView
from AccountApp.models import doctor, patient
from AppointmentApp.models import Appointment

# Create your views here.
def homePage(request,name):
         return HttpResponse(f"Hello, {name}!")


def listDoctors(request):
    doctors= doctor.objects.all()
    return render(request, 'Account/listDoctors.html', {'doctors': doctors})

class ListDoctorView(ListView):
    model=doctor
    template_name='Account/listeDoctors.html'
    context_object_name ='doctors'


class addDoctorView(CreateView):
    model=doctor
    template_name='account/form.html'
    fields= '__all__'
    success_url = reverse_lazy('listDoctors')

class updateDoctorView(UpdateView):
    model=doctor
    template_name='account/form.html'
    fields= '__all__'
    success_url = reverse_lazy('listDoctors')


def detailDoctor(req,id):
    try:
        doctor=doctor.objects.get(pk=id)
        liste_app=doctor.appointment_set.all()
    except doctor.DoesNotExist:
        raise Http404("le docteur n'existe pas")
    return render(req,'account/detail_doctor.html', {
        'doc':doctor , 'liste':liste_app
    })


class detailDoctorView(DetailView):
    model = doctor
    template_name = 'Account/detailDoctor.html'
    context_object_name = 'doctor'
    pk_url_kwarg = 'pk'
    def get_context_data(self, **kwargs):
        # Une méthode prédéfinie de Django
        # Elle permet d'ajouter des données supplémentaires au contexte envoyé au template HTML
        # permet de recevoir un nombre variable d'arguments nommés sous forme de dictionnaire.
        context = super().get_context_data(**kwargs)
        #super() : appeler la méthode de la classe parente
        #self.object : accéder à l'objet médecin récupéré
        #appointements.all() : récupérer tous les rendez-vous du médecin
        context['liste_app'] = self.object.appointements.all()
        #context : dictionnaire des données transmises au template
        return context
        #- return context : retourner les données au template.

class MesRdvs(ListView):
    
    context_object_name ='listerendezvous'
    template_name='Account/RendezVousbyPatient.html'
    def get_queryset(self):
        self.patient= get_object_or_404(patient,pk=self.kwargs['user_id'])
        return (Appointment.objects.filter(patient=self.patient)
                .select_related('doctor'))
    def get_context_data(self, **kwargs):
        context=super().get_context_data(**kwargs)
        context['patient']=self.patient
        return context