# api_app/models.py
from django.db import models
import uuid

class Group(models.Model):
    # Usamos UUID para que los IDs no sean predecibles y sean únicos globalmente
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=200, help_text="Nombre del grupo (ej: Calle 1, Tramo A)")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class PathologyRecord(models.Model):
    # Usamos un enum interno para las opciones de severidad
    class SeverityChoices(models.TextChoices):
        BAJA = 'Baja', 'Baja'
        MEDIA = 'Media', 'Media'
        ALTA = 'Alta', 'Alta'

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    # Relación clave: cada registro pertenece a un grupo. Si se borra el grupo, se borran sus registros.
    group = models.ForeignKey(Group, related_name='records', on_delete=models.CASCADE)
    pathology_name = models.CharField(max_length=100, help_text="Tipo de patología (ej: Bache)")
    severity = models.CharField(max_length=5, choices=SeverityChoices.choices)
    notes = models.TextField(blank=True, null=True, help_text="Observaciones adicionales")
    # El campo para guardar la foto. Se guardará en la carpeta 'media/pathology_photos/'
    photo = models.ImageField(upload_to='pathology_photos/', blank=True, null=True)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.pathology_name} en {self.group.name} ({self.severity})'