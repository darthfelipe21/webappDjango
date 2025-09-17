from django.db import models
from django.contrib.auth.models import User

class Tarea(models.Model):
    usuario = models.ForeignKey(User,
                                on_delete=models.CASCADE, # Si se borra el usuario se borrala todo lo vinculado a el
                                null=True, # El usuario puede ser nulo
                                blank=True) # El usuario puede estar en blanco
    titulo = models.CharField(max_length=150)
    descripcion = models.TextField(null=True, blank=True)
    completo = models.BooleanField(default=False)
    creado = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.titulo

    class Meta:
        ordering = ['completo']