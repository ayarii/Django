from django.contrib import admin
from .models import *

# Register your models here.
class AppointmentInline(admin.TabularInline):
    model = Appointment
    fk_name = 'patient'
    extra = 0


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('doctor', 'patient')
    search_fields = ('doctor__username', 'patient__username')
    list_filter = ('appointment_date',)
    ordering = ('appointment_date',)

    readonly_fields = ('created_at', 'updated_at')

    def confirm_appointment(modeladmin, request, queryset):
        n= queryset.update(status='Confirmed')
        modeladmin.message_user(request, f"{n} rendez-vous confirmés avec succès.")
    def cancel_appointment(modeladmin, request, queryset):
        n= queryset.update(status='Cancelled')
        modeladmin.message_user(request, f"{n} rendez-vous annulés avec succès.")

    actions = ['confirm_appointment', 'cancel_appointment']