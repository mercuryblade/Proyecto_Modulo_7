from django.contrib import admin
from .models import Usuario, Transaccion


@admin.register(Usuario)
class UsuarioAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'email', 'saldo', 'fecha_creacion']
    search_fields = ['nombre', 'email']
    list_filter = ['fecha_creacion']
    ordering = ['-fecha_creacion']


@admin.register(Transaccion)
class TransaccionAdmin(admin.ModelAdmin):
    list_display = ['usuario', 'monto', 'tipo', 'fecha', 'descripcion']
    list_filter = ['tipo', 'fecha', 'usuario']
    search_fields = ['usuario__nombre', 'descripcion']
    ordering = ['-fecha']
