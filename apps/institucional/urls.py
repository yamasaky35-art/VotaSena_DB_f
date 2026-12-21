from rest_framework.routers import DefaultRouter

from .views import (
    CentroFormacionViewSet,
    ListaViewSet,
    SedeViewSet,
)

router = DefaultRouter()
router.register(r'centros-formacion', CentroFormacionViewSet, basename='centro-formacion')
router.register(r'sedes', SedeViewSet, basename='sede')
router.register(r'listas', ListaViewSet, basename='lista')

urlpatterns = router.urls
