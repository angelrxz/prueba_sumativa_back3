from rest_framework import mixins, viewsets
from rest_framework.exceptions import ValidationError
from rest_framework.permissions import IsAuthenticated
from .models import Comic, Editorial, Reserva
from .serializers import ComicSerializer, EditorialSerializer, ReservaSerializer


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


class ReservaViewSet(mixins.ListModelMixin, mixins.RetrieveModelMixin,
                     mixins.CreateModelMixin, viewsets.GenericViewSet):
    # Solo listar, ver detalle y crear: modificar o eliminar responde 405
    serializer_class = ReservaSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        # Cada cuenta solo ve sus propias reservas: una ajena responde 404
        return Reserva.objects.filter(usuario=self.request.user).select_related('comic')

    def perform_create(self, serializer):
        # El dueño se toma del token, no de los datos enviados
        usuario = self.request.user
        reserva = serializer.save(
            usuario=usuario,
            nombre=usuario.get_full_name() or usuario.username,
            correo=usuario.email,
        )
        # Igual que en el sitio: se descuenta del stock lo reservado
        comic = reserva.comic
        comic.stock -= reserva.cantidad
        comic.save()