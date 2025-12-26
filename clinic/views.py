# Create your views here.
from django.shortcuts import render
from .models import Doctor

def schedule_view(request):
    doctors = Doctor.objects.all()
    return render(request, 'clinic/schedule.html', {'doctors': doctors})