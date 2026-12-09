from django.urls import path, include
from cartelera import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('cartelera/', views.cartelera, name='cartelera'),
    path('panel/peliculas/', views.peliculas_admin, name='peliculas_admin'),
    path('panel/peliculas/nueva/', views.pelicula_nueva, name='pelicula_nueva'),
    path('panel/peliculas/<int:id>/editar/', views.pelicula_editar, name='pelicula_editar'),
    path('panel/peliculas/<int:id>/eliminar/', views.pelicula_eliminar, name='pelicula_eliminar'),
    path('panel/salas/', views.salas_admin, name='salas_admin'),
    path('panel/salas/nueva/', views.sala_nueva, name='sala_nueva'),
    path('panel/salas/<int:id>/editar/', views.sala_editar, name='sala_editar'),
    path('panel/funciones/', views.funciones_admin, name='funciones_admin'),
    path('panel/funciones/nueva/', views.funcion_nueva, name='funcion_nueva'),
    path('panel/funciones/<int:id>/editar/', views.funcion_editar, name='funcion_editar'),
    path('reservaciones/', include('reservaciones.urls')),
    path('usuarios/', include('usuarios.urls')),
]