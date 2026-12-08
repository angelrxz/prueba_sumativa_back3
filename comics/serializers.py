from rest_framework import serializers
from .models import Comic, Editorial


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

    def get_agotado(self, comic):
        return comic.stock == 0