from rest_framework import viewsets

from .models import CentroFormacion, Lista, Sede
from .serializers import (
    CentroFormacionSerializer,
    ListaSerializer,
    SedeSerializer,
)


class CentroFormacionViewSet(viewsets.ModelViewSet):
    queryset = CentroFormacion.objects.all()
    serializer_class = CentroFormacionSerializer


class SedeViewSet(viewsets.ModelViewSet):
    queryset = Sede.objects.all()
    serializer_class = SedeSerializer


class ListaViewSet(viewsets.ModelViewSet):
    queryset = Lista.objects.all()
    serializer_class = ListaSerializer
