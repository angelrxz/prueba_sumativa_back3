from django.shortcuts import render
from .models import Comic, Editorial


def inicio(request):
    # Solo los cómics marcados como disponibles
    comics = Comic.objects.filter(disponible=True)

    # Datos que llegan por la URL, por ejemplo: /?q=batman&editorial=2
    texto = request.GET.get('q', '')
    editorial_id = request.GET.get('editorial', '')

    if texto:
        comics = comics.filter(titulo__icontains=texto)
    if editorial_id:
        comics = comics.filter(editorial_id=editorial_id)

    contexto = {
        'comics': comics,
        'editoriales': Editorial.objects.all(),
        'texto': texto,
        'editorial_id': editorial_id,
    }
    return render(request, 'comics/inicio.html', contexto)
