from rest_framework import serializers

from .models import CentroFormacion, Lista, Sede


class CentroFormacionSerializer(serializers.ModelSerializer):
    class Meta:
        model = CentroFormacion
        fields = '__all__'


class SedeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Sede
        fields = '__all__'


class ListaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Lista
        fields = '__all__'
