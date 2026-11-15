from django.shortcuts import render
from .models import Comic


def inicio(request):
    # Solo los cómics marcados como disponibles
    comics = Comic.objects.filter(disponible=True)
    return render(request, 'comics/inicio.html', {'comics': comics})
