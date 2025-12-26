# Create your views here.
from django.shortcuts import render, redirect, get_object_or_404
from clinic.models import Doctor
from .forms import AppointmentForm
from django.contrib import messages


def create_appointment(request, doctor_id):
    doctor = get_object_or_404(Doctor, id=doctor_id)

    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            appointment = form.save(commit=False)
            appointment.patient = request.user if request.user.is_authenticated else None
            appointment.doctor = doctor
            appointment.save()
            messages.success(request, f'Вы успешно записаны к врачу: {doctor.full_name}')
            return redirect('hospital_schedule')
    else:
        form = AppointmentForm(initial={'doctor': doctor})

    return render(request, 'appointments/book.html', {'form': form, 'doctor': doctor})