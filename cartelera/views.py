from datetime import datetime, time, timedelta
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import user_passes_test
from django.utils import timezone
from django.utils.dateparse import parse_date
from .models import Funcion, Pelicula, Sala, Asiento
from .forms import PeliculaForm, SalaForm, SalaEditForm, FuncionForm


def es_admin(usuario):
    return usuario.is_authenticated and usuario.rol == 'administrador'


solo_admin = user_passes_test(es_admin, login_url='/usuarios/login/')


def inicio(request):
    return render(request, 'inicio.html')


def en_turno(funcion, turno):
    hora = timezone.localtime(funcion.fecha_hora).hour
    if turno == 'manana':
        return hora < 14
    if turno == 'tarde':
        return 14 <= hora < 19
    if turno == 'noche':
        return hora >= 19
    return True


def cartelera(request):
    q = request.GET.get('q', '').strip()
    genero = request.GET.get('genero', '').strip()
    fecha = request.GET.get('fecha', '')
    turno = request.GET.get('turno', '')

    funciones = Funcion.objects.filter(activa=True, pelicula__activa=True, fecha_hora__gte=timezone.now()).select_related('pelicula', 'sala')

    if q:
        funciones = funciones.filter(pelicula__titulo__icontains=q)
    if genero:
        funciones = funciones.filter(pelicula__genero__icontains=genero)

    dia = parse_date(fecha) if fecha else None
    if dia:
        inicio_dia = timezone.make_aware(datetime.combine(dia, time.min))
        funciones = funciones.filter(fecha_hora__gte=inicio_dia, fecha_hora__lt=inicio_dia + timedelta(days=1))

    funciones = list(funciones.order_by('pelicula__titulo', 'fecha_hora'))
    if turno:
        funciones = [f for f in funciones if en_turno(f, turno)]

    return render(request, 'cartelera.html', {'funciones': funciones, 'q': q, 'genero': genero, 'fecha': fecha, 'turno': turno})


@solo_admin
def peliculas_admin(request):
    peliculas = Pelicula.objects.all().order_by('titulo')
    return render(request, 'panel/peliculas.html', {'peliculas': peliculas})


@solo_admin
def pelicula_nueva(request):
    if request.method == 'POST':
        form = PeliculaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('peliculas_admin')
    else:
        form = PeliculaForm(initial={'activa': True})
    return render(request, 'panel/pelicula_form.html', {'form': form, 'titulo': 'Nueva película'})


@solo_admin
def pelicula_editar(request, id):
    pelicula = get_object_or_404(Pelicula, id=id)
    if request.method == 'POST':
        form = PeliculaForm(request.POST, instance=pelicula)
        if form.is_valid():
            form.save()
            return redirect('peliculas_admin')
    else:
        form = PeliculaForm(instance=pelicula)
    return render(request, 'panel/pelicula_form.html', {'form': form, 'titulo': 'Editar película'})


@solo_admin
def pelicula_eliminar(request, id):
    pelicula = get_object_or_404(Pelicula, id=id)
    tiene_funciones = Funcion.objects.filter(pelicula=pelicula).exists()
    if request.method == 'POST' and not tiene_funciones:
        pelicula.delete()
        return redirect('peliculas_admin')
    return render(request, 'panel/pelicula_eliminar.html', {'pelicula': pelicula, 'tiene_funciones': tiene_funciones})


@solo_admin
def salas_admin(request):
    salas = Sala.objects.all().order_by('nombre')
    return render(request, 'panel/salas.html', {'salas': salas})


@solo_admin
def sala_nueva(request):
    if request.method == 'POST':
        form = SalaForm(request.POST)
        if form.is_valid():
            sala = form.save()
            asientos = []
            for f in range(sala.filas):
                for n in range(1, sala.asientos_por_fila + 1):
                    asientos.append(Asiento(sala=sala, fila=chr(65 + f), numero=n))
            Asiento.objects.bulk_create(asientos)
            return redirect('salas_admin')
    else:
        form = SalaForm(initial={'activa': True})
    return render(request, 'panel/sala_form.html', {'form': form, 'titulo': 'Nueva sala'})


@solo_admin
def sala_editar(request, id):
    sala = get_object_or_404(Sala, id=id)
    if request.method == 'POST':
        form = SalaEditForm(request.POST, instance=sala)
        if form.is_valid():
            form.save()
            return redirect('salas_admin')
    else:
        form = SalaEditForm(instance=sala)
    return render(request, 'panel/sala_form.html', {'form': form, 'titulo': 'Editar sala'})


@solo_admin
def funciones_admin(request):
    funciones = Funcion.objects.select_related('pelicula', 'sala').order_by('-fecha_hora')
    return render(request, 'panel/funciones.html', {'funciones': funciones})


@solo_admin
def funcion_nueva(request):
    if request.method == 'POST':
        form = FuncionForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('funciones_admin')
    else:
        form = FuncionForm(initial={'activa': True})
    return render(request, 'panel/funcion_form.html', {'form': form, 'titulo': 'Nueva función'})


@solo_admin
def funcion_editar(request, id):
    funcion = get_object_or_404(Funcion, id=id)
    if request.method == 'POST':
        form = FuncionForm(request.POST, instance=funcion)
        if form.is_valid():
            form.save()
            return redirect('funciones_admin')
    else:
        form = FuncionForm(instance=funcion)
    return render(request, 'panel/funcion_form.html', {'form': form, 'titulo': 'Editar función'})