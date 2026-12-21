from rest_framework.routers import DefaultRouter

from .views import (
    ActaViewSet,
    CandidaturaViewSet,
    EleccionViewSet,
    FichaEleccionViewSet,
    TipoEleccionViewSet,
    VotoViewSet,
)

router = DefaultRouter()
router.register(r'elecciones', EleccionViewSet, basename='eleccion')
router.register(r'actas', ActaViewSet, basename='acta')
router.register(r'tipos-eleccion', TipoEleccionViewSet, basename='tipo-eleccion')
router.register(r'candidaturas', CandidaturaViewSet, basename='candidatura')
router.register(r'votos', VotoViewSet, basename='voto')
router.register(r'fichas-eleccion', FichaEleccionViewSet, basename='ficha-eleccion')

urlpatterns = router.urls
