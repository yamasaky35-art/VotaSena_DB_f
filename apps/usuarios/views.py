from rest_framework import viewsets

from .models import (
    Aprendiz,
    Instructor,
    InstructorPermiso,
    Persona,
    Permiso,
    Reporte,
    Rol,
    RolPermiso,
    SedePersona,
)
from .serializers import (
    AprendizSerializer,
    InstructorPermisoSerializer,
    InstructorSerializer,
    PersonaSerializer,
    PermisoSerializer,
    ReporteSerializer,
    RolPermisoSerializer,
    RolSerializer,
    SedePersonaSerializer,
)


class PersonaViewSet(viewsets.ModelViewSet):
    queryset = Persona.objects.all()
    serializer_class = PersonaSerializer


class AprendizViewSet(viewsets.ModelViewSet):
    queryset = Aprendiz.objects.all()
    serializer_class = AprendizSerializer


class RolViewSet(viewsets.ModelViewSet):
    queryset = Rol.objects.all()
    serializer_class = RolSerializer


class PermisoViewSet(viewsets.ModelViewSet):
    queryset = Permiso.objects.all()
    serializer_class = PermisoSerializer


class RolPermisoViewSet(viewsets.ModelViewSet):
    queryset = RolPermiso.objects.all()
    serializer_class = RolPermisoSerializer


class SedePersonaViewSet(viewsets.ModelViewSet):
    queryset = SedePersona.objects.all()
    serializer_class = SedePersonaSerializer


class InstructorViewSet(viewsets.ModelViewSet):
    queryset = Instructor.objects.all()
    serializer_class = InstructorSerializer


class InstructorPermisoViewSet(viewsets.ModelViewSet):
    queryset = InstructorPermiso.objects.all()
    serializer_class = InstructorPermisoSerializer


class ReporteViewSet(viewsets.ModelViewSet):
    queryset = Reporte.objects.all()
    serializer_class = ReporteSerializer
