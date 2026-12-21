from rest_framework import serializers

from .models import Acta, Candidatura, Eleccion, FichaEleccion, TipoEleccion, Voto


class EleccionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Eleccion
        fields = '__all__'


class ActaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Acta
        fields = '__all__'


class VotoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Voto
        fields = '__all__'


class TipoEleccionSerializer(serializers.ModelSerializer):
    class Meta:
        model = TipoEleccion
        fields = '__all__'


class CandidaturaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Candidatura
        fields = '__all__'


class FichaEleccionSerializer(serializers.ModelSerializer):
    class Meta:
        model = FichaEleccion
        fields = '__all__'
