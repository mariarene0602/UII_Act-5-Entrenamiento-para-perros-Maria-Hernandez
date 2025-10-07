from django.db import models

# Create your models here.
# Clase Entrenador con los campos nombre, años de experiencia y fecha de contratación
class Entrenador(models.Model):
    nombre = models.CharField(max_length=100)
    anios_experiencia = models.IntegerField(default=0)
    fecha_contratacion = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.nombre}"
