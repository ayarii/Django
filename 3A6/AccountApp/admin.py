from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import *
from AppointmentApp.admin import AppointmentInline


# Register your models here.

@admin.register(user)
class CustomUserAdmin(UserAdmin):
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Informations personnelles', {'fields': ('first_name', 'last_name', 'email')}),
    )

@admin.register(doctor)
class doctorAdmin(admin.ModelAdmin):
    #pass
    list_display = ('username','licence_number')
    search_fields = ('phone','licence_number')
    list_filter = ('username',)
    ordering = ('licence_number',)
    fieldsets = (
        ('Compte', {'fields': ('username', 'first_name', 'last_name', 'email')}),
        ('Médecin', {'fields': ('licence_number', 'phone',)}),
    )
 
@admin.register(patient)
class patientAdmin(admin.ModelAdmin):
    list_display = ('username','national_id')
    search_fields = ('phone','national_id')
    list_filter = ('username',)
    ordering = ('national_id',)
    fieldsets = (
        ('Compte', {'fields': ('username', 'first_name', 'last_name', 'email')}),
        ('Patient', {'fields': ('national_id', 'phone', 'birth_date')}),
    ) 
    inlines = [AppointmentInline]

@admin.register(Speciality)
class SpecialityAdmin(admin.ModelAdmin):
    pass
