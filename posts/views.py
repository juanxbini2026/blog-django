from django.shortcuts import render


def inicio(request):
    """Muestra la página de inicio del blog."""
    return render(request, "posts/inicio.html")
