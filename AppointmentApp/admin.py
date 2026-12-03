from datetime import timedelta

from django.contrib import admin
from django.utils import timezone

from AppointmentApp.models import Appointment


# 3.5 : historique dans la fiche du patient
class AppointmentInline(admin.StackedInline):
    model = Appointment
    fk_name = 'patient'
    extra = 0
    fields = ('doctor', 'appointment_date', 'duration_minutes',
              'status', 'reason', 'prescription')
    ordering = ('-appointment_date',)


# 4.3 : filtre personnalisé
class DateRangeFilter(admin.SimpleListFilter):
    title = "date du rendez-vous"
    parameter_name = 'date_range'

    def lookups(self, request, model_admin):
        return (
            ('today', "Aujourd'hui"),
            ('week', "Cette semaine"),
            ('upcoming', "À venir"),
        )

    def queryset(self, request, queryset):
        today = timezone.localdate()
        if self.value() == 'today':
            return queryset.filter(appointment_date__date=today)
        if self.value() == 'week':
            start = today - timedelta(days=today.weekday())   # lundi
            end = start + timedelta(days=6)                    # dimanche
            return queryset.filter(appointment_date__date__range=(start, end))
        if self.value() == 'upcoming':
            return queryset.filter(appointment_date__gt=timezone.now())
        return queryset


# 4.8 : actions
@admin.action(description="Confirmer les rendez-vous sélectionnés")
def confirm_appointments(modeladmin, request, queryset):
    n = queryset.update(status=Appointment.Status.CONFIRMED)
    modeladmin.message_user(request, f"{n} rendez-vous confirmé(s).")


@admin.action(description="Annuler les rendez-vous sélectionnés")
def cancel_appointments(modeladmin, request, queryset):
    n = queryset.update(status=Appointment.Status.CANCELLED)
    modeladmin.message_user(request, f"{n} rendez-vous annulé(s).")


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('appointment_date', 'doctor', 'patient',
                    'duration_minutes', 'status')                       # 4.2
    list_filter = ('status', 'doctor', DateRangeFilter)                 # 4.3
    search_fields = ('patient__last_name', 'patient__national_id',
                     'doctor__last_name', 'doctor__license_number')     # 4.4
    ordering = ('-appointment_date',)                                   # 4.5
    readonly_fields = ('created_at', 'updated_at')                      # 4.6
    fieldsets = (                                                       # 4.7
        ("Participants", {"fields": ("doctor", "patient")}),
        ("Planification", {"fields": ("appointment_date", "duration_minutes", "status")}),
        ("Dossier", {"fields": ("reason", "prescription")}),
        ("Suivi", {"fields": ("created_at", "updated_at")}),
    )
    actions = [confirm_appointments, cancel_appointments]               # 4.8