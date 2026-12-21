from django.shortcuts import render
from rest_framework import viewsets

from .models import CentroFormacion, Sede
from .serializers import (
    CentroFormacionSerializer,
    SedeSerializer,
)

class CentroFormacionViewSet(viewsets.ModelViewSet):
    queryset = CentroFormacion.objects.all()
    serializer_class = CentroFormacionSerializer

class SedeViewSet(viewsets.ModelViewSet):
    queryset = Sede.objects.all()
    serializer_class = SedeSerializer

# Create your views here.
