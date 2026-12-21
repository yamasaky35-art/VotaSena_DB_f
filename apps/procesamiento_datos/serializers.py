from rest_framework import serializers

from .models import AprendizTemporal, ErrorImportacion, Importacion


class ImportacionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Importacion
        fields = '__all__'


class AprendizTemporalSerializer(serializers.ModelSerializer):
    class Meta:
        model = AprendizTemporal
        fields = '__all__'


class ErrorImportacionSerializer(serializers.ModelSerializer):
    class Meta:
        model = ErrorImportacion
        fields = '__all__'
