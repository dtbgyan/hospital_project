from django.urls import path
from .views import schedule_view

urlpatterns = [
    path('schedule/', schedule_view, name='hospital_schedule'),
]