from django.db import models
import uuid

class TipoEleccion(models.model):
    id_tipo_eleccion = models.BigAutoField(primary_key=True)
    representante = models.CharField(max_length=50)
    vocero = models.CharField(max_length=50) 

    def __str__(self):
        return f'Representantes {self.representante}'

class Eleccion(models.Model):
    id_eleccion = models.BigAutoField(primary_key=True)
    fecha_inicio_eleccion = models.DateField()
    fecha_fin_eleccion = models.DateField()
    estado = models.BooleanField(default=True)
    descripcion = models.TextField()
    id_tipo_eleccion = models.ForeignKey(TipoEleccion, on_delete=models.CASCADE, db_column='id_tipo_eleccion')
    id_rol = models.ForeignKey('academico.Rol', on_delete=models.CASCADE, db_column='id_rol')

    def __str__(self):
        return f'El tipo de eleccion es {self.tipo_eleccion} teniendo inicio el día {self.fecha_inicio_eleccion}'

class Acta(models.Model):
    id_acta = models.BigAutoField(primary_key=True)
    descripcion_acta = models.TextField()
    url_documento = models.CharField(max_length=250)
    id_eleccion = models.ForeignKey(Eleccion, on_delete=models.CASCADE, db_column='id_eleccion')

    def __str__(self):
        return f'El id del acta es {self.id_acta} la descripcion es {self.descripcion_acta}'

class Candidatura(models.Model):
    id_candudatura = models.BigAutoField(primary_key=True)
    propuesta_candidato = models.TextField()
    nivel_jerarquico = models.SmallAutoField()
    num_documento = models.ForeignKey('usuarios.Aprendiz', on_delete=models.CASCADE, db_column='num_documento')
    num_persona_registra = models.ForeignKey('usuarios.Persona', on_delete=models.CASCADE, db_column='num_documento')
    id_eleccion = models.ForeignKey(Eleccion, on_delete=models.CASCADE, db_column='id_eleccion')

    def __str__(self):
        return f'Propuesta del candidato {self.propuesta_candidato}'

class Voto(models.Model):
    id_voto = models.BigAutoField(primary_key=True)
    fecha_voto = models.DateField()
    id_eleccion = models.ForeignKey(Eleccion, on_delete=models.CASCADE, db_column='id_eleccion')
    num_documento = models.ForeignKey('usuarios.Aprendiz', on_delete=models.CASCADE, db_column='num_documento')

    def __str__(self):
        return f'Su identificador del voto es {self.id_voto} y la fecha del dia {self.fecha_voto}'

class FichaEleccion(models.Model):
    numero_ficha = models.ForeignKey('academico.Ficha', on_delete=models.CASCADE, db_column='numero_ficha')
    id_eleccion = models.ForeignKey(Eleccion, on_delete=models.CASCADE, db_column='id_eleccion')

    class Meta:
        unique_together = (('numero_ficha', 'id_eleccion'),)

    def __str__(self):
        return f'{self.numero_ficha}'
