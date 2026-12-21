from rest_framework import viewsets

from .models import AprendizTemporal, ErrorImportacion, Importacion
from .serializers import (
    AprendizTemporalSerializer,
    ErrorImportacionSerializer,
    ImportacionSerializer,
)


class ImportacionViewSet(viewsets.ModelViewSet):
    queryset = Importacion.objects.all()
    serializer_class = ImportacionSerializer


class AprendizTemporalViewSet(viewsets.ModelViewSet):
    queryset = AprendizTemporal.objects.all()
    serializer_class = AprendizTemporalSerializer


class ErrorImportacionViewSet(viewsets.ModelViewSet):
    queryset = ErrorImportacion.objects.all()
    serializer_class = ErrorImportacionSerializer
