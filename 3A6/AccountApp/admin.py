from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import *



# Register your models here.

@admin.register(user)
class userAdmin(UserAdmin):
    pass

@admin.register(doctor)
class doctorAdmin(admin.ModelAdmin):
    list_display = ('username','licence_number')
    search_fields = ('phone','licence_number')
    list_filter = ('username',)
    ordering = ('licence_number',)

@admin.register(patient)
class patientAdmin(admin.ModelAdmin):
    pass 

@admin.register(Speciality)
class SpecialityAdmin(admin.ModelAdmin):
    pass