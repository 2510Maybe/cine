from django import forms
from .models import Pelicula, Sala, Funcion


class PeliculaForm(forms.ModelForm):
    class Meta:
        model = Pelicula
        fields = ['titulo', 'sinopsis', 'genero', 'clasificacion', 'duracion_min', 'poster', 'activa']
        labels = {
            'titulo': 'Título',
            'sinopsis': 'Sinopsis',
            'genero': 'Género',
            'clasificacion': 'Clasificación',
            'duracion_min': 'Duración (minutos)',
            'poster': 'Póster (nombre del archivo)',
            'activa': 'Activa',
        }


TIPOS = [('2D', '2D'), ('3D', '3D'), ('VIP', 'VIP')]


class SalaForm(forms.ModelForm):
    tipo = forms.ChoiceField(choices=TIPOS, label='Tipo')

    class Meta:
        model = Sala
        fields = ['nombre', 'filas', 'asientos_por_fila', 'tipo', 'activa']
        labels = {
            'nombre': 'Nombre',
            'filas': 'Filas',
            'asientos_por_fila': 'Asientos por fila',
            'activa': 'Activa',
        }

    def clean_filas(self):
        filas = self.cleaned_data['filas']
        if filas < 1 or filas > 26:
            raise forms.ValidationError('Las filas deben ser de 1 a 26')
        return filas

    def clean_asientos_por_fila(self):
        asientos = self.cleaned_data['asientos_por_fila']
        if asientos < 1 or asientos > 30:
            raise forms.ValidationError('Los asientos por fila deben ser de 1 a 30')
        return asientos


class SalaEditForm(forms.ModelForm):
    tipo = forms.ChoiceField(choices=TIPOS, label='Tipo')

    class Meta:
        model = Sala
        fields = ['nombre', 'tipo', 'activa']
        labels = {
            'nombre': 'Nombre',
            'activa': 'Activa',
        }


IDIOMAS = [('doblada', 'Doblada'), ('subtitulada', 'Subtitulada')]


class FuncionForm(forms.ModelForm):
    idioma = forms.ChoiceField(choices=IDIOMAS, label='Idioma')
    fecha_hora = forms.DateTimeField(
        label='Fecha y hora',
        widget=forms.DateTimeInput(format='%Y-%m-%dT%H:%M', attrs={'type': 'datetime-local'}),
        input_formats=['%Y-%m-%dT%H:%M']
    )

    class Meta:
        model = Funcion
        fields = ['pelicula', 'sala', 'fecha_hora', 'precio', 'idioma', 'activa']
        labels = {
            'pelicula': 'Película',
            'sala': 'Sala',
            'precio': 'Precio',
            'activa': 'Activa',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['pelicula'].queryset = Pelicula.objects.filter(activa=True)
        self.fields['sala'].queryset = Sala.objects.filter(activa=True)

    def clean_precio(self):
        precio = self.cleaned_data['precio']
        if precio <= 0:
            raise forms.ValidationError('El precio debe ser mayor a cero')
        return precio

    def clean(self):
        datos = super().clean()
        sala = datos.get('sala')
        fecha_hora = datos.get('fecha_hora')
        if sala and fecha_hora:
            repetida = Funcion.objects.filter(sala=sala, fecha_hora=fecha_hora)
            if self.instance.pk:
                repetida = repetida.exclude(pk=self.instance.pk)
            if repetida.exists():
                raise forms.ValidationError('Ya hay una función en esa sala a esa hora')
        return datos