from django.http import HttpResponse
from django.shortcuts import render

from AccountApp.models import Doctor

# Create your views here.

def index(request):
    return HttpResponse("Welcome to AccountApp!")
def indexa(request, name):
    return HttpResponse(f"Hello {name}, welcome to AccountApp!")
def listDoctors(request):
    doctors=Doctor.objects.all()
    return render(request , 'Account/listDoctors.html', {'doctors':doctors})