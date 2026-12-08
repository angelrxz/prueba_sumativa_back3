from rest_framework import serializers
from .forms import rut_es_valido
from .models import Comic, Editorial, Reserva


class EditorialSerializer(serializers.ModelSerializer):
    class Meta:
        model = Editorial
        fields = ['id', 'nombre', 'pais']


class ComicSerializer(serializers.ModelSerializer):
    # En vez del número de la editorial, se muestra su nombre
    editorial = serializers.StringRelatedField()
    # Campo calculado: True si no quedan ejemplares
    agotado = serializers.SerializerMethodField()

    class Meta:
        model = Comic
        fields = ['id', 'titulo', 'autor', 'editorial', 'numero_tomo', 'tapa_dura',
                  'fecha_publicacion', 'descripcion', 'precio', 'stock', 'agotado',
                  'disponible', 'portada']
                # Por la API solo se pueden cambiar precio, stock y disponible
        read_only_fields = ['titulo', 'autor', 'numero_tomo', 'tapa_dura',
                            'fecha_publicacion', 'descripcion', 'portada']

    def get_agotado(self, comic):
        return comic.stock == 0



class ReservaSerializer(serializers.ModelSerializer):
    comic_titulo = serializers.CharField(source='comic.titulo', read_only=True)
    cantidad = serializers.IntegerField(min_value=1, max_value=3)
    # total() es un método del modelo: precio del cómic por la cantidad
    total = serializers.IntegerField(read_only=True)

    class Meta:
        model = Reserva
        fields = ['id', 'codigo', 'comic', 'comic_titulo', 'rut', 'cantidad', 'total',
                  'nombre', 'correo', 'fecha']
        # Estos datos no se envían: los pone el servidor
        read_only_fields = ['codigo', 'nombre', 'correo', 'fecha']

    def validate_rut(self, rut):
        if not rut_es_valido(rut):
            raise serializers.ValidationError('El RUT no es válido. Ejemplo: 12.345.678-5')
        return rut

    def validate_comic(self, comic):
        if not comic.disponible:
            raise serializers.ValidationError('Este cómic no está disponible.')
        if comic.stock == 0:
            raise serializers.ValidationError('Este cómic está agotado.')
        return comic

    def validate(self, datos):
        # Validación que usa dos campos a la vez: la cantidad no puede superar el stock
        comic = datos['comic']
        if datos['cantidad'] > comic.stock:
            raise serializers.ValidationError(
                {'cantidad': f'No hay stock suficiente. Ejemplares disponibles: {comic.stock}'}
            )
        return datos