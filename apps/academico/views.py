from rest_framework import viewsets

from .models import Ficha, Jornada, ProgramaFormacion, ProgramaSede
from .serializers import (
    FichaSerializer,
    JornadaSerializer,
    ProgramaFormacionSerializer,
    ProgramaSedeSerializer,
)


class ProgramaFormacionViewSet(viewsets.ModelViewSet):
    queryset = ProgramaFormacion.objects.all()
    serializer_class = ProgramaFormacionSerializer


class ProgramaSedeViewSet(viewsets.ModelViewSet):
    queryset = ProgramaSede.objects.all()
    serializer_class = ProgramaSedeSerializer


class JornadaViewSet(viewsets.ModelViewSet):
    queryset = Jornada.objects.all()
    serializer_class = JornadaSerializer


class FichaViewSet(viewsets.ModelViewSet):
    queryset = Ficha.objects.all()
    serializer_class = FichaSerializer
