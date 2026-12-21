from rest_framework.routers import DefaultRouter

from .views import (
    AprendizTemporalViewSet,
    ErrorImportacionViewSet,
    ImportacionViewSet,
)

router = DefaultRouter()
router.register(r'importaciones', ImportacionViewSet, basename='importacion')
router.register(r'aprendices-temporales', AprendizTemporalViewSet, basename='aprendiz-temporal')
router.register(r'errores-importacion', ErrorImportacionViewSet, basename='error-importacion')

urlpatterns = router.urls
