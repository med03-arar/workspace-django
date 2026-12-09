from django.contrib.auth.models import AbstractUser
from django.core.exceptions import ValidationError
from django.core.validators import MinLengthValidator, RegexValidator
from django.db import models
from django.utils import timezone


def validate_past_date(value):
    if value >= timezone.localdate():
        raise ValidationError("La date de naissance doit être dans le passé.")


class User(AbstractUser):
    pass


class Specialty(models.Model):
    name = models.CharField(max_length=50)

    class Meta:
        verbose_name = 'Specialty'
        verbose_name_plural = 'Specialties'

    def __str__(self):
        return f"Appointment {self.id} - {self.patient.username} with Dr. {self.doctor.username} "


class Doctor(User):
    license_number = models.CharField(
        max_length=6,
        unique=True,
        validators=[MinLengthValidator(6)],
    )
    phone = models.CharField(
        max_length=8,
        validators=[RegexValidator(r'^\d{8}$', 'Le téléphone doit contenir 8 chiffres.')],
    )
    specialties = models.ManyToManyField(Specialty, related_name='doctors', blank=True)

    class Meta:
        verbose_name = 'Doctor'
        verbose_name_plural = 'Doctors'


class Patient(User):
    national_id = models.CharField(
        max_length=8,
        unique=True,
        validators=[RegexValidator(r'^\d{8}$', "Le CIN doit contenir 8 chiffres.")],
    )
    phone = models.CharField(
        max_length=8,
        validators=[RegexValidator(r'^\d{8}$', 'Le téléphone doit contenir 8 chiffres.')],
    )
    birth_date = models.DateField(validators=[validate_past_date])

    class Meta:
        verbose_name = 'Patient'
        verbose_name_plural = 'Patients'