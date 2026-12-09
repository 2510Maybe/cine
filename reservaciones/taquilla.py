from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import user_passes_test
from django.urls import reverse
from .models import Reservacion, Boleto


def es_taquilla(usuario):
    return usuario.is_authenticated and usuario.rol in ('taquilla', 'administrador')


solo_taquilla = user_passes_test(es_taquilla, login_url='/usuarios/login/')


@solo_taquilla
def taquilla(request):
    codigo = request.GET.get('codigo', '').strip().upper()
    reservacion = None
    error = None

    if codigo:
        if codigo.isdigit() and len(codigo) < 10:
            reservacion = Reservacion.objects.filter(id=int(codigo)).select_related('usuario', 'funcion__pelicula', 'funcion__sala').first()
        else:
            boleto = Boleto.objects.filter(codigo=codigo).select_related('reservacion__usuario', 'reservacion__funcion__pelicula', 'reservacion__funcion__sala').first()
            if boleto:
                reservacion = boleto.reservacion
        if not reservacion:
            error = 'No se encontró esa reservación'

    return render(request, 'taquilla/buscar.html', {'reservacion': reservacion, 'error': error, 'codigo': codigo})


@solo_taquilla
def cobrar(request, id):
    reservacion = get_object_or_404(Reservacion, id=id)
    if request.method == 'POST' and reservacion.estado == 'pendiente':
        reservacion.estado = 'pagada'
        reservacion.empleado = request.user
        reservacion.save()
    return redirect(reverse('taquilla') + '?codigo=' + str(id))


@solo_taquilla
def entrada(request, id):
    reservacion = get_object_or_404(Reservacion, id=id)
    if request.method == 'POST' and reservacion.estado == 'pagada':
        reservacion.estado = 'utilizada'
        reservacion.save()
    return redirect(reverse('taquilla') + '?codigo=' + str(id))