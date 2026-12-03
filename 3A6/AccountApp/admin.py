from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import *



# Register your models here.

@admin.register(user)
class userAdmin(UserAdmin):
    pass

@admin.register(doctor)
class doctorAdmin(UserAdmin):
    pass

@admin.register(patient)
class patientAdmin(UserAdmin):
    pass 

@admin.register(Speciality)
class SpecialityAdmin(admin.ModelAdmin):
    pass