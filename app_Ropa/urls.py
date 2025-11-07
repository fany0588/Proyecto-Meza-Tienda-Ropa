from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('inicio_sesion/', views.inicio_sesion, name='inicio_sesion'),
    path('registro/', views.registro, name='registro'),
    path('cerrar_sesion/', views.cerrar_sesion, name='cerrar_sesion'),
    path('perfil/', views.perfil_cliente, name='perfil'),
    path('editar_perfil/', views.editar_perfil, name='editar_perfil'),

    # Categorías
    path('mujer/', views.mujer, name='mujer'),
    path('hombre/', views.hombre, name='hombre'),
    path('ninas/', views.ninas, name='ninas'),
    path('ninos/', views.ninos, name='ninos'),

    # Carrito, Favoritos y Reseñas
    path('carrito/', views.carrito, name='carrito'),
    path('favoritos/', views.favoritos, name='favoritos'),
    path('reseñas/', views.reseñas, name='reseñas'),
    path('reseñas/eliminar/<int:id>/', views.eliminar_reseña, name='eliminar_reseña'),
]
