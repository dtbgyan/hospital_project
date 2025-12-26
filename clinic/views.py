# Create your views here.
from django.shortcuts import render
from .models import Doctor

def schedule_view(request):
    # Получаем всех врачей вместе с их расписанием
    doctors = Doctor.objects.all()
    return render(request, 'clinic/schedule.html', {'doctors': doctors})