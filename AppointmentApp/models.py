from django.db import models
from django.core.exceptions import ValidationError
from django.utils import timezone


class Status(models.TextChoices):
    PENDING = 'PENDING', 'Pending'
    CONFIRMED = 'CONFIRMED', 'Confirmed'
    CANCELLED = 'CANCELLED', 'Cancelled'


class Appointment(models.Model):
    reason = models.TextField()
    prescription = models.FileField(
        upload_to='prescriptions/',
        blank=True,
        null=True
    )
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING
    )
    duration_minutes = models.PositiveIntegerField(default=30)
    appointment_date = models.DateTimeField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    doctor = models.ForeignKey(
        'AccountApp.Doctor',
        on_delete=models.CASCADE
    )
    patient = models.ForeignKey(
        'AccountApp.Patient',
        on_delete=models.CASCADE
    )

    def clean(self):
        if self.appointment_date and self.appointment_date <= timezone.now():
            if not self.pk:
                raise ValidationError({
                    'appointment_date': 'La date du rendez-vous doit être dans le futur.'
                })

            old_date = Appointment.objects.filter(pk=self.pk).values_list(
                'appointment_date', flat=True
            ).first()

            if old_date != self.appointment_date:
                raise ValidationError({
                    'appointment_date': 'La nouvelle date doit être dans le futur.'
                })

    class Meta:
        verbose_name = 'Appointment'
        verbose_name_plural = 'Appointments'
        ordering = ['appointment_date']
        constraints = [
            models.UniqueConstraint(
                fields=['doctor', 'appointment_date'],
                name='unique_doctor_appointment_date'
            )
        ]



def __str__(self):
    date = timezone.localtime(self.appointment_date).strftime('%d/%m/%Y %H:%M')
    return f"{self.patient.get_full_name() or self.patient.username} – " \
           f"Dr {self.doctor.get_full_name() or self.doctor.username} – {date}"