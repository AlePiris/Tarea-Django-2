from django.urls import path
from . import views
urlpatterns = [
path('alumno/', views.lista_alumnos, name='lista_alumnos'),
]