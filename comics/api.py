from rest_framework import viewsets
from rest_framework.exceptions import ValidationError
from .models import Comic, Editorial
from .serializers import ComicSerializer, EditorialSerializer


class EditorialViewSet(viewsets.ReadOnlyModelViewSet):
    # Solo lectura: GET /api/editoriales/ y GET /api/editoriales/<id>/
    queryset = Editorial.objects.all()
    serializer_class = EditorialSerializer


class ComicViewSet(viewsets.ReadOnlyModelViewSet):
    # Solo lectura: GET /api/comics/ y GET /api/comics/<id>/
    serializer_class = ComicSerializer

    def get_queryset(self):
        # El público solo ve los cómics disponibles
        comics = Comic.objects.filter(disponible=True).select_related('editorial')

        # Filtros opcionales en la dirección: /api/comics/?editorial=2&buscar=batman
        editorial = self.request.query_params.get('editorial')
        buscar = self.request.query_params.get('buscar')

        if editorial:
            if not editorial.isdigit():
                raise ValidationError({'editorial': 'Debe ser el número (id) de una editorial.'})
            comics = comics.filter(editorial_id=editorial)
        if buscar:
            comics = comics.filter(titulo__icontains=buscar)

        return comics