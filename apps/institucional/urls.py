from rest_framework.routers import DefaultRouter

from .views import (
    CentroFormacionViewSet,
    SedeViewSet,
)

router = DefaultRouter()
router.register(r'centros-formacion', CentroFormacionViewSet, basename='centro-formacion')
router.register(r'sedes', SedeViewSet, basename='sede')

urlpatterns = router.urls
