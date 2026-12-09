
from django.db import models


class Pelicula(models.Model):
    titulo = models.CharField(max_length=150)
    sinopsis = models.TextField(null=True, blank=True)
    genero = models.CharField(max_length=50, null=True, blank=True)
    clasificacion = models.CharField(max_length=10, null=True, blank=True)
    duracion_min = models.IntegerField()
    poster = models.CharField(max_length=255, null=True, blank=True)
    activa = models.BooleanField(default=True)

    class Meta:
        managed = False
        db_table = 'cartelera_pelicula'

    def __str__(self):
        return self.titulo


class Sala(models.Model):
    nombre = models.CharField(max_length=50, unique=True)
    filas = models.IntegerField()
    asientos_por_fila = models.IntegerField()
    tipo = models.CharField(max_length=5, default='2D')
    activa = models.BooleanField(default=True)

    class Meta:
        managed = False
        db_table = 'cartelera_sala'

    def __str__(self):
        return self.nombre


class Funcion(models.Model):
    pelicula = models.ForeignKey(Pelicula, on_delete=models.RESTRICT)
    sala = models.ForeignKey(Sala, on_delete=models.RESTRICT)
    fecha_hora = models.DateTimeField()
    precio = models.DecimalField(max_digits=8, decimal_places=2)
    idioma = models.CharField(max_length=15)
    activa = models.BooleanField(default=True)

    class Meta:
        managed = False
        db_table = 'cartelera_funcion'


class Asiento(models.Model):
    sala = models.ForeignKey(Sala, on_delete=models.CASCADE)
    fila = models.CharField(max_length=1)
    numero = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'cartelera_asiento'