from datetime import datetime, time, timedelta
from django.shortcuts import render
from django.contrib.auth.decorators import user_passes_test
from django.db.models import Sum, Count
from django.utils import timezone
from django.utils.dateparse import parse_date
from .models import Reservacion, Boleto


def es_admin(usuario):
    return usuario.is_authenticated and usuario.rol == 'administrador'


solo_admin = user_passes_test(es_admin, login_url='/usuarios/login/')


def inicio_dia(texto):
    dia = parse_date(texto) if texto else None
    if dia:
        return timezone.make_aware(datetime.combine(dia, time.min))
    return None


@solo_admin
def reportes(request):
    desde = request.GET.get('desde', '')
    hasta = request.GET.get('hasta', '')

    todas = Reservacion.objects.all()
    inicio = inicio_dia(desde)
    fin = inicio_dia(hasta)
    if inicio:
        todas = todas.filter(fecha__gte=inicio)
    if fin:
        todas = todas.filter(fecha__lt=fin + timedelta(days=1))

    pagadas = todas.filter(estado__in=['pagada', 'utilizada'])
    boletos = Boleto.objects.filter(reservacion__in=pagadas)

    contexto = {
        'desde': desde,
        'hasta': hasta,
        'ingresos': pagadas.aggregate(t=Sum('total'))['t'] or 0,
        'num_reservaciones': pagadas.count(),
        'num_boletos': boletos.count(),
        'num_canceladas': todas.filter(estado='cancelada').count(),
        'por_estado': todas.values('estado').annotate(cantidad=Count('id')).order_by('estado'),
        'por_pelicula': boletos.values('funcion__pelicula__titulo').annotate(cantidad=Count('id'), ingresos=Sum('precio')).order_by('-ingresos'),
        'por_sala': boletos.values('funcion__sala__nombre').annotate(cantidad=Count('id'), ingresos=Sum('precio')).order_by('-ingresos'),
        'por_metodo': pagadas.values('metodo_pago').annotate(ventas=Count('id'), ingresos=Sum('total')).order_by('-ingresos'),
        'en_linea': pagadas.filter(empleado__isnull=True).aggregate(ventas=Count('id'), ingresos=Sum('total')),
        'en_taquilla': pagadas.filter(empleado__isnull=False).aggregate(ventas=Count('id'), ingresos=Sum('total')),
        'por_empleado': pagadas.filter(empleado__isnull=False).values('empleado__first_name', 'empleado__last_name').annotate(ventas=Count('id'), ingresos=Sum('total')).order_by('-ingresos'),
    }
    return render(request, 'panel/reportes.html', contexto)