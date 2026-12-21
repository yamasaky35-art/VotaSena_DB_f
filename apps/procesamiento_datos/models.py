import uuid
from django.db import models

class Importacion(models.Model):
    
    id_importacion = models.BigAutoField(
        primary_key=True
    )
    
    class Estado(models.TextChoices):
        RECIBIDO = "RECIBIDO", "Recibido"
        PENDIENTE = "PENDIENTE", "Pendiente"
        ENCOLADO = "ENCOLADO", "Encolado"
        VALIDANDO = "VALIDANDO", "Validando"
        INSPECCIONANDO = "INSPECCIONANDO", "Inspeccionando"
        LISTO_PARA_CONFIRMAR = (
            "LISTO_PARA_CONFIRMAR",
            "Listo para confirmar"
        )
        RECHAZADO = "RECHAZADO", "Rechazado"
        ERROR = "ERROR", "Error"
        CONFIRMADO = "CONFIRMADO", "Confirmado"
    
    # NÚMERO DE DOCUMENTO DE LA PERSONA RESPONSABLE DE LA IMPORTACIÓN 
    #Y ES LA PK DEL MODELO PERSONA
    num_documento = models.ForeignKey(
        "usuarios.Persona",
        to_field="num_documento",
        on_delete=models.PROTECT,
        related_name="importaciones"
    )

    # FICHA SELECCIONADA O CREADA PARA LA IMPORTACIÓN
    #Y ES LA PK DEL MODELO FICHA
    numero_ficha = models.ForeignKey(
        "academico.Ficha",
        to_field="numero_ficha",
        on_delete=models.PROTECT,
        related_name="importaciones"
    )
    
    estado = models.CharField(
        max_length=30,
        choices=Estado.choices,
        default=Estado.RECIBIDO
    )
    
    total_registros = models.PositiveIntegerField(default=0)
    registros_procesados = models.PositiveIntegerField(default=0)
    nombre_archivo = models.CharField(max_length=255)
    validos = models.PositiveIntegerField(default=0)
    errores = models.PositiveIntegerField(default=0)
    intentos = models.PositiveSmallIntegerField(default=0)
    
    token = models.UUIDField(
        default=uuid.uuid4,
        null=True,
        blank=True
    )
    
    fecha_recepcion = models.DateTimeField(auto_now_add=True)
    fecha_inicio = models.DateField(null=True, blank=True)
    fecha_fin = models.DateField(null=True, blank=True)
    
    class Meta:
        db_table = "importacion"
        
    def __str__(self):
        return f"Importacion {self.pk} - {self.nombre_archivo}"
    
# =====================================================
# MODELO: APRENDIZ_TEMPORAL
# =====================================================

class AprendizTemporal(models.Model):
    
    class EstadoValidacion(models.TextChoices):
        PENDIENTE = "PENDIENTE", "Pendiente"
        VALIDANDO = "VALIDANDO", "Validando"
        CON_ERRORES = "CON_ERRORES", "Con errores"
        CON_ADVERTENCIAS = "CON_ADVERTENCIAS", "Con advertencias"
        
    id_temporal = models.BigAutoField(
        primary_key=True
    )
    
    id_importacion = models.ForeignKey(
        "Importacion",
        on_delete=models.CASCADE,
        related_name="aprendices_temporales"
    )
    
    numero_de_fila = models.PositiveIntegerField()
    datos_originales = models.JSONField()
    
    estado_validacion = models.CharField(
        max_length=30,
        choices=EstadoValidacion.choices,
        default=EstadoValidacion.PENDIENTE
    )
    
    class Meta:
        db_table = "aprendiz_temporal"
        constraints = [
            models.UniqueConstraint(
                fields=["id_importacion", "numero_de_fila"],
                name="uq_importacion_numero_de_fila"
            )
        ]
        
    def __str__(self):
        return (
            f"fila {self.numero_de_fila} - {self.id_importacion_id}"
        )
        
# =====================================================
# MODELO: ERROR_IMPORTACION
# =====================================================

class ErrorImportacion(models.Model):

    id_error = models.BigAutoField(
        primary_key=True
    )

    id_importacion = models.ForeignKey(
        "Importacion",
        on_delete=models.CASCADE,
        related_name="errores_importacion"
    )

    id_temporal = models.ForeignKey(
        "AprendizTemporal",
        on_delete=models.CASCADE,
        related_name="errores",
        null=True,
        blank=True
    )
    
    campo = models.CharField(
        max_length=100,
        null=True,
        blank=True
    )
    
    codigo_error = models.CharField(max_length=50)
    
    descripcion = models.TextField()

    class Meta:
        db_table = "error_importacion"

    def __str__(self):
        return (
            f"Error {self.id_error} - {self.id_importacion_id}"
        )
    
    
    
    