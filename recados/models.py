from django.db import models


class Recado(models.Model):
    autor = models.CharField(max_length=50)
    texto = models.TextField(max_length=280)
    avatar = models.CharField(max_length=30, default="pikachu")
    likes = models.PositiveIntegerField(default=0)
    creado = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-creado"]

    def __str__(self):
        return f"{self.autor}: {self.texto}"
