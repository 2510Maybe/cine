from django.urls import path
from . import views
from . import empleados

urlpatterns = [
    path('registro/', views.registro, name='registro'),
    path('login/', views.iniciar_sesion, name='login'),
    path('logout/', views.cerrar_sesion, name='logout'),
    path('panel/empleados/', empleados.empleados_admin, name='empleados_admin'),
    path('panel/empleados/nuevo/', empleados.empleado_nuevo, name='empleado_nuevo'),
    path('panel/empleados/<int:id>/estado/', empleados.empleado_estado, name='empleado_estado'),
]