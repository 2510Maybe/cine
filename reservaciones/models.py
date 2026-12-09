from django.db import models
from django.conf import settings
from django.utils import timezone
from cartelera.models import Funcion, Asiento


class Reservacion(models.Model):
    usuario = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.RESTRICT, related_name='reservaciones')
    empleado = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.RESTRICT, null=True, blank=True, related_name='ventas')
    funcion = models.ForeignKey(Funcion, on_delete=models.RESTRICT)
    metodo_pago = models.CharField(max_length=10)
    tarjeta_marca = models.CharField(max_length=20, null=True, blank=True)
    tarjeta_final = models.CharField(max_length=4, null=True, blank=True)
    estado = models.CharField(max_length=20, default='pendiente')
    total = models.DecimalField(max_digits=8, decimal_places=2)
    fecha = models.DateTimeField(default=timezone.now)

    class Meta:
        managed = False
        db_table = 'reservaciones_reservacion'


class Boleto(models.Model):
    reservacion = models.ForeignKey(Reservacion, on_delete=models.CASCADE)
    funcion = models.ForeignKey(Funcion, on_delete=models.RESTRICT)
    asiento = models.ForeignKey(Asiento, on_delete=models.RESTRICT)
    precio = models.DecimalField(max_digits=8, decimal_places=2)
    codigo = models.CharField(max_length=20, unique=True)

    class Meta:
        managed = False
        db_table = 'reservaciones_boleto'


class Cancelacion(models.Model):
    reservacion = models.OneToOneField(Reservacion, on_delete=models.CASCADE)
    motivo = models.CharField(max_length=255)
    estado = models.CharField(max_length=20, default='pendiente')
    respuesta = models.CharField(max_length=255, null=True, blank=True)
    fecha = models.DateTimeField(default=timezone.now)
    fecha_respuesta = models.DateTimeField(null=True, blank=True)

    class Meta:
        managed = False
        db_table = 'reservaciones_cancelacion'