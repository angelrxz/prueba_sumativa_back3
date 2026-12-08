from rest_framework import viewsets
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
        return Comic.objects.filter(disponible=True).select_related('editorial')