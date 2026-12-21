from rest_framework import serializers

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


class PersonaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Persona
        fields = '__all__'


class AprendizSerializer(serializers.ModelSerializer):
    class Meta:
        model = Aprendiz
        fields = '__all__'


class RolSerializer(serializers.ModelSerializer):
    class Meta:
        model = Rol
        fields = '__all__'


class PermisoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Permiso
        fields = '__all__'


class RolPermisoSerializer(serializers.ModelSerializer):
    class Meta:
        model = RolPermiso
        fields = '__all__'


class SedePersonaSerializer(serializers.ModelSerializer):
    class Meta:
        model = SedePersona
        fields = '__all__'


class InstructorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Instructor
        fields = '__all__'


class InstructorPermisoSerializer(serializers.ModelSerializer):
    class Meta:
        model = InstructorPermiso
        fields = '__all__'


class ReporteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Reporte
        fields = '__all__'
