from django import forms
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import user_passes_test
from .models import Usuario


def es_admin(usuario):
    return usuario.is_authenticated and usuario.rol == 'administrador'


solo_admin = user_passes_test(es_admin, login_url='/usuarios/login/')


class EmpleadoForm(forms.ModelForm):
    password1 = forms.CharField(label='Contraseña', widget=forms.PasswordInput)
    password2 = forms.CharField(label='Confirmar contraseña', widget=forms.PasswordInput)

    class Meta:
        model = Usuario
        fields = ['username', 'first_name', 'last_name', 'email', 'telefono']
        labels = {
            'username': 'Usuario',
            'first_name': 'Nombre',
            'last_name': 'Apellido',
            'email': 'Correo electrónico',
            'telefono': 'Teléfono',
        }

    def clean(self):
        datos = super().clean()
        if datos.get('password1') != datos.get('password2'):
            raise forms.ValidationError('Las contraseñas no coinciden')
        return datos

    def save(self, commit=True):
        empleado = super().save(commit=False)
        empleado.set_password(self.cleaned_data['password1'])
        empleado.rol = 'taquilla'
        if commit:
            empleado.save()
        return empleado


@solo_admin
def empleados_admin(request):
    empleados = Usuario.objects.filter(rol='taquilla').order_by('first_name')
    return render(request, 'panel/empleados.html', {'empleados': empleados})


@solo_admin
def empleado_nuevo(request):
    if request.method == 'POST':
        form = EmpleadoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('empleados_admin')
    else:
        form = EmpleadoForm()
    return render(request, 'panel/empleado_form.html', {'form': form})


@solo_admin
def empleado_estado(request, id):
    empleado = get_object_or_404(Usuario, id=id, rol='taquilla')
    if request.method == 'POST':
        empleado.is_active = not empleado.is_active
        empleado.save()
    return redirect('empleados_admin')