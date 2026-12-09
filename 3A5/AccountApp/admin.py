from django.contrib import admin

from AccountApp.models import *
from django.contrib.auth.admin import UserAdmin
from AppointmentApp.admin import AppointmentInline

# Register your models here.
@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    #pass
    list_display = ('username', 'licence_number', 'phone')
    ordering = ('username',)
    search_fields = ('username',)
    list_filter = ('licence_number',)
    fieldsets = (
        ('Information générale', {'fields': ('username', 'first_name', 'last_name', 'email')}),
        ('Médecin', {'fields': ('licence_number', 'phone', 'specialities')}),
    )
@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('username', 'national_id',)
    ordering = ('username',)
    search_fields = ('username','national_id')
    list_filter = ('national_id',)
    fieldsets = (
        ('Compte', {'fields': ('username', 'first_name', 'last_name', 'email')}),
        ('Patient', {'fields': ('national_id', 'phone', 'birth_date')}),
    )
    inlines = [AppointmentInline]

@admin.register(Speciality)
class SpecialityAdmin(admin.ModelAdmin):
    list_display = ('name',)
    ordering = ('name',)
    search_fields = ('name',)

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    # Formulaire de création (mot de passe haché) enrichi
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Informations personnelles', {'fields': ('first_name', 'last_name', 'email')}),
    )