from django.urls import path
from . import views

urlpatterns = [
    # Home / Dashboard
    path('', views.home, name='home'),
    
    # CRUD Usuarios
    path('usuarios/', views.usuario_lista, name='usuario_lista'),
    path('usuarios/crear/', views.usuario_crear, name='usuario_crear'),
    path('usuarios/<int:pk>/', views.usuario_detalle, name='usuario_detalle'),
    path('usuarios/<int:pk>/editar/', views.usuario_editar, name='usuario_editar'),
    path('usuarios/<int:pk>/eliminar/', views.usuario_eliminar, name='usuario_eliminar'),
    
    # CRUD Transacciones
    path('transacciones/', views.transaccion_lista, name='transaccion_lista'),
    path('transacciones/crear/', views.transaccion_crear, name='transaccion_crear'),
    path('transacciones/<int:pk>/', views.transaccion_detalle, name='transaccion_detalle'),
    path('transacciones/<int:pk>/editar/', views.transaccion_editar, name='transaccion_editar'),
    path('transacciones/<int:pk>/eliminar/', views.transaccion_eliminar, name='transaccion_eliminar'),
]
