from django.urls import path
from . import views

urlpatterns = [
    # передаем ID врача
    path('book/<int:doctor_id>/', views.create_appointment, name='book_appointment'),
]