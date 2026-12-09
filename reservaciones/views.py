import random
import string
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.db import transaction, IntegrityError
from django.utils import timezone
from cartelera.models import Funcion, Asiento
from .models import Reservacion, Boleto


def generar_codigo():
    return ''.join(random.choices(string.ascii_uppercase + string.digits, k=10))


@login_required(login_url='/usuarios/login/')
def reservar(request, funcion_id):
    funcion = get_object_or_404(Funcion, id=funcion_id, activa=True, pelicula__activa=True)
    error = None

    if funcion.fecha_hora < timezone.now():
        return render(request, 'reservaciones/reservar.html', {'funcion': funcion, 'filas': {}, 'error': 'Esta función ya pasó'})

    if request.method == 'POST':
        ids = [int(i) for i in request.POST.getlist('asientos') if i.isdigit()]
        metodo = request.POST.get('metodo_pago')
        marca = request.POST.get('tarjeta_marca', '').strip()
        final = request.POST.get('tarjeta_final', '').strip()

        if not ids:
            error = 'Elige al menos un asiento'
        elif len(ids) > 8:
            error = 'Máximo 8 asientos por reservación'
        elif metodo not in ('efectivo', 'tarjeta'):
            error = 'Elige un método de pago'
        elif metodo == 'tarjeta' and (not marca or len(final) != 4 or not final.isdigit()):
            error = 'Escribe la marca y los últimos 4 dígitos de la tarjeta'
        else:
            asientos = list(Asiento.objects.filter(id__in=ids, sala=funcion.sala))
            if len(asientos) != len(ids):
                error = 'Hay asientos que no son válidos'
            else:
                try:
                    with transaction.atomic():
                        reservacion = Reservacion.objects.create(
                            usuario=request.user,
                            funcion=funcion,
                            metodo_pago=metodo,
                            tarjeta_marca=marca if metodo == 'tarjeta' else None,
                            tarjeta_final=final if metodo == 'tarjeta' else None,
                            estado='pagada' if metodo == 'tarjeta' else 'pendiente',
                            total=funcion.precio * len(asientos),
                        )
                        for a in asientos:
                            Boleto.objects.create(
                                reservacion=reservacion,
                                funcion=funcion,
                                asiento=a,
                                precio=funcion.precio,
                                codigo=generar_codigo(),
                            )
                    return redirect('mis_reservaciones')
                except IntegrityError:
                    error = 'Alguno de los asientos ya fue tomado, elige otros'

    ocupados = set(Boleto.objects.filter(funcion=funcion).values_list('asiento_id', flat=True))
    filas = {}
    for a in Asiento.objects.filter(sala=funcion.sala).order_by('fila', 'numero'):
        filas.setdefault(a.fila, []).append({'id': a.id, 'numero': a.numero, 'ocupado': a.id in ocupados})
    return render(request, 'reservaciones/reservar.html', {'funcion': funcion, 'filas': filas, 'error': error})


@login_required(login_url='/usuarios/login/')
def mis_reservaciones(request):
    reservaciones = Reservacion.objects.filter(usuario=request.user).select_related('funcion__pelicula', 'funcion__sala').prefetch_related('boleto_set__asiento').order_by('-fecha')
    return render(request, 'reservaciones/mis_reservaciones.html', {'reservaciones': reservaciones})