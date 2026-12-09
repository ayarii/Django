from time import timezone

from django.contrib import admin
from django.http import request

from AppointmentApp.models import Appointment
from datetime import timedelta

class DateAppointementFilter(admin.SimpleListFilter):
    title='date du rdv'
    parameter_name='filter'
    def lookups(self, request, model_admin):
        return [('today','Today'),
                ('upcomming','Upcomming App'),
                ('week','This week')]
    def queryset(self, request, queryset):
        today=timezone.localdate()
        if self.value()=='today':
            return queryset.filter(appointment_date=today)
        if self.value()=='upcomming': 
            return  queryset.filter(appointment_date__gt=today)
        if self.value()=='week': 
            start=today- timedelta(days=today.weekday())
            end=start+ timedelta(days=6)
            return queryset.filter(appointment_date__range=(start,end))
        return queryset
    
# Register your models here.
class AppointmentInline(admin.StackedInline):
    model = Appointment
    extra = 0

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('patient', 'doctor', 'appointement_date', 'Status','duration_minute')
    #list_filter = ('status', 'doctor', DateRangeFilter)
    search_fields = ('patient__username', 'doctor__username', 'appointement_date')
    ordering = ('-appointement_date',) 
    fieldsets = (
    ("Participants", {"fields": ("doctor", "patient")}),
    ("Planification", {"fields": ("appointement_date", "duration_minute", "Status")}),
    ("Dossier", {"fields": ("reason",)}),
    ("Suivi", {"fields": ("createdAt", "updatedAt")}),
    )
    readonly_fields = ('createdAt', 'updatedAt')
    def confirm_appointment(modeladmin, request, queryset):
        n= queryset.update(Status='Confirmed')
        modeladmin.message_user(request, f"{n} rendez-vous confirmés avec succès.")
    def cancel_appointment(modeladmin, request, queryset):
        n= queryset.update(Status='Cancelled')
        modeladmin.message_user(request, f"{n} rendez-vous annulés avec succès.")

    actions = ['confirm_appointment', 'cancel_appointment']
