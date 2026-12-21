from django.db import models
import uuid

# Modelo de rol
class Rol(models.Model):
    id_rol = models.CharField(max_length=10, primary_key=True)
    nombre_rol = models.CharField(max_length=50, unique=True)
    nivel_jerarquico = models.SmallIntegerField()

    def __str__(self):
        return f'Su rol es {self.nombre_rol}'
    
#Modelo permisos
class Permiso(models.Model):
    id_permiso = models.CharField(max_length=10, primary_key=True)
    nombre_permiso = models.CharField(max_length=50, unique=True)
    descripcion = models.TextField()

    def __str__(self):
        return f'Su permiso es {self.nombre_permiso}'
    
# Modelo intermedio entre Rol y Permiso
class RolPermiso(models.Model):
    id_rol = models.ForeignKey(Rol, on_delete=models.CASCADE, db_column='id_rol')
    id_permiso = models.ForeignKey(Permiso, on_delete=models.CASCADE, db_column='id_permiso')

    class Meta:
        unique_together = (('id_rol', 'id_permiso'),)

    def __str__(self):
        return f'Rol {self.id_rol} tiene permiso {self.id_permiso}'

# Modelo de persona
class Persona(models.Model):
    num_documento = models.CharField(max_length=10, primary_key=True)
    tipo_documento = models.CharField(max_length=2)
    foto = models.CharField(max_length=255, blank=True, null=True)
    nombre_p = models.CharField(max_length=80)
    nombre_s = models.CharField(max_length=80, blank=True, null=True)
    apellido_p = models.CharField(max_length=80)
    apellido_s = models.CharField(max_length=80, blank=True, null=True)
    correo_institucional = models.EmailField(max_length=200, unique=True, blank=True, null=True)
    correo_personal = models.EmailField(max_length=200, unique=True)
    telefono = models.CharField(max_length=20)
    direccion = models.CharField(max_length=150)
    fecha_nacimiento = models.DateField()
    ciudad_residencia = models.CharField(max_length=60)
    estado = models.BooleanField(default=True)
    id_rol = models.ForeignKey(Rol, on_delete=models.CASCADE, db_column='id_rol')
    uuid_lista = models.ForeignKey('institucional.Lista', on_delete=models.SET_NULL, null=True, blank=True, db_column='uuid_lista')

    def __str__(self):
        return f'Su tipo de identificacion es {self.tipo_documento} y su numero de documento {self.num_documento} identificado {self.nombre_p} {self.apellido_p}'


# Tercera tabla intermedia entre Persona y Sede
class SedePersona(models.Model):
    num_documento = models.ForeignKey(Persona, on_delete=models.CASCADE, db_column='num_documento')
    codigo_sede = models.ForeignKey('institucional.Sede', on_delete=models.CASCADE, db_column='codigo_sede')

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['num_documento', 'codigo_sede'], name='uq_sede_persona')
        ]

    def __str__(self):
        return f'Su numero de documento es {self.num_documento} y su sede es {self.codigo_sede}'

class Aprendiz(models.Model):
    num_documento = models.OneToOneField(Persona, on_delete=models.CASCADE, primary_key=True, db_column='num_documento')
    numero_ficha = models.ForeignKey('academico.Ficha', on_delete=models.CASCADE, db_column='numero_ficha')
    
    def __str__(self):
        return f'Su numero de documento es {self.num_documento} y su ficha es {self.numero_ficha}'
    
# Modulo instructor

class Instructor(models.Model):
    num_documento = models.OneToOneField(Persona, on_delete=models.CASCADE, primary_key=True, db_column='num_documento')

    def __str__(self):
        return f'Su numero de documento es {self.num_documento}'
    
# Modulo intermadio entre instructor y permiso

class InstructorPermiso(models.Model):
    num_documento = models.ForeignKey(Instructor, on_delete=models.CASCADE, db_column='num_documento')
    id_permiso = models.ForeignKey(Permiso, on_delete=models.CASCADE, db_column='id_permiso')

    class Meta:
        unique_together = (('num_documento', 'id_permiso'),)

    def __str__(self):
        return f'Instructor {self.num_documento} tiene permiso {self.id_permiso}'
    
# Modulo reporte

class Reporte(models.Model):
    id_reporte = models.BigAutoField(primary_key=True)
    descripcion = models.TextField()
    num_documento = models.ForeignKey(Persona, on_delete=models.CASCADE, db_column='num_documento')
    fecha_reporte = models.DateField(auto_now_add=True)

    def __str__(self):
        return f'Reporte {self.id_reporte} de la persona {self.num_documento} en la fecha {self.fecha_reporte}'
    