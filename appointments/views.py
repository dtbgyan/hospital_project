# Create your views here.
from django.shortcuts import render, redirect
from .forms import AppointmentForm
from django.contrib import messages


def create_appointment(request):
    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            appointment = form.save(commit=False)
            appointment.patient = request.user  # Привязываем к текущему пользователю
            appointment.save()
            messages.success(request, 'Вы успешно записаны на прием!')
            return redirect('hospital_schedule')
    else:
        form = AppointmentForm()

    return render(request, 'appointments/book.html', {'form': form})