from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from comics.api import ComicViewSet, EditorialViewSet, ReservaViewSet

# El router crea las rutas de la API: /api/editoriales/, /api/comics/ y /api/reservas/
router = DefaultRouter()
router.register('editoriales', EditorialViewSet, basename='api-editorial')
router.register('comics', ComicViewSet, basename='api-comic')
router.register('reservas', ReservaViewSet, basename='api-reserva')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtener'),
    path('api/token/renovar/', TokenRefreshView.as_view(), name='token_renovar'),
    path('api/', include(router.urls)),
    path('', include('comics.urls')),
]

# En modo desarrollo, Django sirve las imágenes subidas (carpeta media)
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)