import uuid

from django.db import models



class CentroFormacion(models.Model):
    nit = models.CharField(max_length=20, primary_key=True)
    nombre = models.CharField(max_length=150, unique=True)
    correo = models.EmailField(max_length=200, unique=True)
    id_municipio = models.ForeignKey('ubicacion.Municipio', on_delete=models.CASCADE, db_column='id_municipio')

    def __str__(self):
        return f'Nombre del centro de formacion {self.nombre}'



class Sede(models.Model):
    codigo_sede = models.CharField(max_length=20, primary_key=True)
    nombre_sede = models.CharField(max_length=100)
    direccion_sede = models.CharField(max_length=150)
    telefono = models.CharField(max_length=20)
    nit = models.ForeignKey(CentroFormacion, on_delete=models.CASCADE, db_column='nit')

    def __str__(self):
        return f'La sede es {self.nombre_sede} ubicado en {self.direccion_sede} y su numero de contacto {self.telefono}'
    
# Modulo lista

class TipoListaChoices(models.TextChoices):
    PRINCIPAL = 'Principal', 'Principal'
    ALTERNATIVA = 'Alternativa', 'Alternativa'


class Lista(models.Model):
    uuid_lista = models.UUIDField(default=uuid.uuid4, primary_key=True, editable=False)
    tipo_lista = models.CharField(max_length=50, choices=TipoListaChoices.choices, default=TipoListaChoices.PRINCIPAL)
    id_clave = models.CharField(max_length=50, unique=True)
    valor = models.CharField(max_length=100)
    descripcion = models.TextField()

    class Meta:
        db_table = 'lista'

    def __str__(self):
        return f'{self.valor} ({self.tipo_lista})'