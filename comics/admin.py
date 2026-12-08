from django.contrib import admin
from .models import Editorial, Comic, Reserva
from .templatetags.formato import formato_pesos


@admin.register(Editorial)
class EditorialAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'pais']
    search_fields = ['nombre']


@admin.register(Comic)
class ComicAdmin(admin.ModelAdmin):
    list_display = ['titulo', 'editorial', 'numero_tomo', 'stock', 'precio_en_pesos', 'tapa_dura', 'disponible']
    list_filter = ['editorial', 'tapa_dura']
    search_fields = ['titulo']

    @admin.display(description='Precio', ordering='precio')
    def precio_en_pesos(self, obj):
        return formato_pesos(obj.precio)


@admin.register(Reserva)
class ReservaAdmin(admin.ModelAdmin):
    list_display = ['codigo', 'comic', 'usuario', 'nombre', 'rut', 'cantidad', 'fecha']
    list_filter = ['comic', 'usuario']
    search_fields = ['nombre', 'rut', 'usuario__username']
