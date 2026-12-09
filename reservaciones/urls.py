from django.urls import path
from . import views
from . import cancelaciones
from . import taquilla
from . import venta
from . import reportes

urlpatterns = [
    path('reservar/<int:funcion_id>/', views.reservar, name='reservar'),
    path('mis-reservaciones/', views.mis_reservaciones, name='mis_reservaciones'),
    path('cancelar/<int:id>/', cancelaciones.solicitar_cancelacion, name='cancelar_reservacion'),
    path('panel/cancelaciones/', cancelaciones.cancelaciones_admin, name='cancelaciones_admin'),
    path('panel/cancelaciones/<int:id>/responder/', cancelaciones.responder_cancelacion, name='responder_cancelacion'),
    path('panel/reportes/', reportes.reportes, name='reportes'),
    path('taquilla/', taquilla.taquilla, name='taquilla'),
    path('taquilla/<int:id>/cobrar/', taquilla.cobrar, name='cobrar'),
    path('taquilla/<int:id>/entrada/', taquilla.entrada, name='entrada'),
    path('taquilla/vender/', venta.vender_lista, name='vender_lista'),
    path('taquilla/vender/<int:funcion_id>/', venta.vender, name='vender'),
]