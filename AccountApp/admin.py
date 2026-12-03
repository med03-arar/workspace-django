from django.contrib import admin
from django.contrib.auth import get_user_model
from django.contrib.auth.admin import UserAdmin

from AccountApp.models import Doctor, Patient, Specialty
from AppointmentApp.admin import AppointmentInline

User = get_user_model()


# 3.4 : User (mot de passe haché, formulaire de création dédié)
@admin.register(User)
class CustomUserAdmin(UserAdmin):
    add_fieldsets = UserAdmin.add_fieldsets + (
        (None, {"classes": ("wide",),
                "fields": ("first_name", "last_name", "email")}),
    )


# 3.1
@admin.register(Specialty)
class SpecialtyAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)
    ordering = ('name',)


# 3.2 + 3.6
@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('last_name', 'first_name', 'license_number', 'phone')
    list_filter = ('specialties',)
    search_fields = ('license_number', 'last_name', 'first_name')
    ordering = ('last_name',)
    fieldsets = (
        ("Compte", {"fields": ("username", "first_name", "last_name", "email")}),
        ("Médecin", {"fields": ("license_number", "phone", "specialties")}),
    )


# 3.3 + 3.5 + 3.6
@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('last_name', 'first_name', 'national_id', 'phone', 'birth_date')
    search_fields = ('last_name', 'first_name', 'national_id')
    ordering = ('last_name',)
    inlines = [AppointmentInline]                      # 3.5
    fieldsets = (
        ("Compte", {"fields": ("username", "first_name", "last_name", "email")}),
        ("Patient", {"fields": ("national_id", "phone", "birth_date")}),
    )