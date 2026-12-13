"""Rutas de la app posts: cada dirección apunta a una vista de views.py."""
from django.urls import path

from . import views

urlpatterns = [
    path("", views.inicio, name="inicio"),
    path("acerca/", views.acerca, name="acerca"),
]
