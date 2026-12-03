from django.contrib import admin
from .models import *

# Register your models here.
@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('doctor', 'patient')
    search_fields = ('doctor__username', 'patient__username')
    list_filter = ('appointment_date',)
    ordering = ('appointment_date',)