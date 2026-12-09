from django.shortcuts import render, redirect, get_object_or_404
from django.db import transaction, IntegrityError
from django.urls import reverse
from django.utils import timezone
from cartelera.models import Funcion, Asiento
from usuarios.models import Usuario
from .models import Reservacion, Boleto
from .views import generar_codigo
from .taquilla import solo_taquilla


def cliente_mostrador():
    usuario = Usuario.objects.filter(username='mostrador').first()
    if not usuario:
        usuario = Usuario(username='mostrador', first_name='Cliente', last_name='Mostrador', email='mostrador@cine.com', rol='cliente', is_active=False)
        usuario.set_unusable_password()
        usuario.save()
    return usuario


@solo_taquilla
def vender_lista(request):
    funciones = Funcion.objects.filter(activa=True, pelicula__activa=True, fecha_hora__gte=timezone.now()).select_related('pelicula', 'sala').order_by('fecha_hora')
    return render(request, 'taquilla/vender_lista.html', {'funciones': funciones})


@solo_taquilla
def vender(request, funcion_id):
    funcion = get_object_or_404(Funcion, id=funcion_id, activa=True, pelicula__activa=True)
    error = None

    if funcion.fecha_hora < timezone.now():
        return render(request, 'taquilla/vender.html', {'funcion': funcion, 'filas': {}, 'error': 'Esta función ya pasó'})

    if request.method == 'POST':
        ids = [int(i) for i in request.POST.getlist('asientos') if i.isdigit()]
        metodo = request.POST.get('metodo_pago')
        marca = request.POST.get('tarjeta_marca', '').strip()
        final = request.POST.get('tarjeta_final', '').strip()

        if not ids:
            error = 'Elige al menos un asiento'
        elif len(ids) > 8:
            error = 'Máximo 8 asientos por venta'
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
                            usuario=cliente_mostrador(),
                            empleado=request.user,
                            funcion=funcion,
                            metodo_pago=metodo,
                            tarjeta_marca=marca if metodo == 'tarjeta' else None,
                            tarjeta_final=final if metodo == 'tarjeta' else None,
                            estado='pagada',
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
                    return redirect(reverse('taquilla') + '?codigo=' + str(reservacion.id))
                except IntegrityError:
                    error = 'Alguno de los asientos ya fue tomado, elige otros'

    ocupados = set(Boleto.objects.filter(funcion=funcion).values_list('asiento_id', flat=True))
    filas = {}
    for a in Asiento.objects.filter(sala=funcion.sala).order_by('fila', 'numero'):
        filas.setdefault(a.fila, []).append({'id': a.id, 'numero': a.numero, 'ocupado': a.id in ocupados})
    return render(request, 'taquilla/vender.html', {'funcion': funcion, 'filas': filas, 'error': error})