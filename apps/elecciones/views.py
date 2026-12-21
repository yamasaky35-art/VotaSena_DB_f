from rest_framework import viewsets

from .models import Acta, Candidatura, Eleccion, FichaEleccion, TipoEleccion, Voto
from .serializers import (
    ActaSerializer,
    CandidaturaSerializer,
    EleccionSerializer,
    FichaEleccionSerializer,
    TipoEleccionSerializer,
    VotoSerializer,
)


class EleccionViewSet(viewsets.ModelViewSet):
    queryset = Eleccion.objects.all()
    serializer_class = EleccionSerializer


class ActaViewSet(viewsets.ModelViewSet):
    queryset = Acta.objects.all()
    serializer_class = ActaSerializer


class VotoViewSet(viewsets.ModelViewSet):
    queryset = Voto.objects.all()
    serializer_class = VotoSerializer


class TipoEleccionViewSet(viewsets.ModelViewSet):
    queryset = TipoEleccion.objects.all()
    serializer_class = TipoEleccionSerializer


class CandidaturaViewSet(viewsets.ModelViewSet):
    queryset = Candidatura.objects.all()
    serializer_class = CandidaturaSerializer


class FichaEleccionViewSet(viewsets.ModelViewSet):
    queryset = FichaEleccion.objects.all()
    serializer_class = FichaEleccionSerializer
