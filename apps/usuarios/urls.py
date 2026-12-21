from rest_framework.routers import DefaultRouter

from .views import (
    AprendizViewSet,
    InstructorPermisoViewSet,
    InstructorViewSet,
    PersonaViewSet,
    PermisoViewSet,
    ReporteViewSet,
    RolPermisoViewSet,
    RolViewSet,
    SedePersonaViewSet,
)

router = DefaultRouter()
router.register(r'personas', PersonaViewSet, basename='persona')
router.register(r'aprendices', AprendizViewSet, basename='aprendiz')
router.register(r'roles', RolViewSet, basename='rol')
router.register(r'permisos', PermisoViewSet, basename='permiso')
router.register(r'roles-permisos', RolPermisoViewSet, basename='rol-permiso')
router.register(r'sedes-personas', SedePersonaViewSet, basename='sede-persona')
router.register(r'instructores', InstructorViewSet, basename='instructor')
router.register(r'instructores-permisos', InstructorPermisoViewSet, basename='instructor-permiso')
router.register(r'reportes', ReporteViewSet, basename='reporte')

urlpatterns = router.urls
