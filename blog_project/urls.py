"""Rutas principales del proyecto blog_project.

Conecta el panel de administración y delega en posts/urls.py
las rutas de la app posts.
"""
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    path("", include("posts.urls")),
]
