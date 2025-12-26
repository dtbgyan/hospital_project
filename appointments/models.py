# Create your models here.
from django.db import models
from django.contrib.auth.models import User
from clinic.models import Doctor

class Schedule(models.Model):
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, related_name='schedules')
    date = models.DateField(verbose_name="Дата приема")
    start_time = models.TimeField(verbose_name="Начало приема")
    end_time = models.TimeField(verbose_name="Конец приема")

    def __str__(self):
        return f"{self.doctor} - {self.date}"

class Appointment(models.Model):
    patient = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Пациент")
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, verbose_name="Врач")
    date_time = models.DateTimeField(verbose_name="Время записи")
    is_taken = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.patient} к {self.doctor} на {self.date_time}"