from django.db import models
from django.contrib.auth.models import User


class Tarea(models.Model):
    #Se importa la tabla User de Auth prediseñada. On_delete: qué sucede si un usuario es eliminado, CASCADE permite eliminar la tarea también
    #null si este valor puede ser null
    #blank permite que el registro pueda pasarse en blanco
    usuario = models.ForeignKey(User,
                                on_delete=models.CASCADE,
                                null=True,
                                blank=True)
    titulo = models.CharField(max_length=200)
    descripcion = models.TextField(null=True,
                                   blank=True)
    completo = models.BooleanField(default=False)
    creado = models.DateTimeField(auto_now_add=True)

    # Método que permitirá autoimprimir el string de la tarea
    def __str__(self):
        return self.titulo

    # Esta clase permitirá que las tareas completas se vayan al fondo de la lista.
    class Meta:
        ordering = ['completo']