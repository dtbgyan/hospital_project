# Create your models here.
from django.db import models

class Specialization(models.Model):
    name = models.CharField(max_length=100, verbose_name="Специализация")

    def __str__(self):
        return self.name

class Doctor(models.Model):
    full_name = models.CharField(max_length=255, verbose_name="ФИО врача")
    specialization = models.ForeignKey(Specialization, on_delete=models.CASCADE, verbose_name="Специальность")
    cabinet = models.CharField(max_length=10, verbose_name="Кабинет")

    def __str__(self):
        return f"{self.full_name} ({self.specialization})"