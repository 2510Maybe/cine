from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.db import transaction
from django.utils import timezone
from .models import Reservacion, Boleto, Cancelacion


def es_admin(usuario):
    return usuario.is_authenticated and usuario.rol == 'administrador'


solo_admin = user_passes_test(es_admin, login_url='/usuarios/login/')


@login_required(login_url='/usuarios/login/')
def solicitar_cancelacion(request, id):
    reservacion = get_object_or_404(Reservacion, id=id, usuario=request.user)
    error = None
    puede = True

    if reservacion.estado not in ('pendiente', 'pagada'):
        error = 'Esta reservación no se puede cancelar'
        puede = False
    elif reservacion.funcion.fecha_hora < timezone.now():
        error = 'La función ya pasó'
        puede = False
    elif Cancelacion.objects.filter(reservacion=reservacion).exists():
        error = 'Ya enviaste una solicitud de cancelación'
        puede = False
    elif request.method == 'POST':
        motivo = request.POST.get('motivo', '').strip()
        if not motivo:
            error = 'Escribe el motivo'
        else:
            Cancelacion.objects.create(reservacion=reservacion, motivo=motivo)
            return redirect('mis_reservaciones')

    return render(request, 'reservaciones/cancelar.html', {'reservacion': reservacion, 'error': error, 'puede': puede})


@solo_admin
def cancelaciones_admin(request):
    cancelaciones = Cancelacion.objects.select_related('reservacion__usuario', 'reservacion__funcion__pelicula').order_by('-fecha')
    return render(request, 'panel/cancelaciones.html', {'cancelaciones': cancelaciones})


@solo_admin
def responder_cancelacion(request, id):
    cancelacion = get_object_or_404(Cancelacion, id=id, estado='pendiente')
    if request.method == 'POST':
        decision = request.POST.get('decision')
        respuesta = request.POST.get('respuesta', '').strip()
        if decision == 'aprobar':
            with transaction.atomic():
                cancelacion.estado = 'aprobada'
                cancelacion.respuesta = respuesta or None
                cancelacion.fecha_respuesta = timezone.now()
                cancelacion.save()
                reservacion = cancelacion.reservacion
                reservacion.estado = 'cancelada'
                reservacion.save()
                Boleto.objects.filter(reservacion=reservacion).delete()
        elif decision == 'rechazar':
            cancelacion.estado = 'rechazada'
            cancelacion.respuesta = respuesta or None
            cancelacion.fecha_respuesta = timezone.now()
            cancelacion.save()
    return redirect('cancelaciones_admin')