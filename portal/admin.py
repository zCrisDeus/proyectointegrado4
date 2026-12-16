from django.contrib import admin
from .models import (
    Establecimiento, Programa, SolicitudOIRS,
    EncuestaSatisfaccion, Noticia, Perfil
)


@admin.register(Establecimiento)
class EstablecimientoAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'tipo', 'direccion', 'telefono', 'tiene_sar', 'activo']
    list_filter = ['tipo', 'activo', 'tiene_sar']
    search_fields = ['nombre', 'direccion']


@admin.register(Programa)
class ProgramaAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'publico_objetivo', 'activo']
    list_filter = ['activo']


@admin.register(SolicitudOIRS)
class SolicitudOIRSAdmin(admin.ModelAdmin):
    list_display = ['folio', 'tipo', 'nombre_solicitante', 'estado', 'fecha_creacion']
    list_filter = ['tipo', 'estado', 'canal']
    search_fields = ['folio', 'nombre_solicitante', 'asunto']
    readonly_fields = ['folio', 'fecha_creacion']


@admin.register(EncuestaSatisfaccion)
class EncuestaSatisfaccionAdmin(admin.ModelAdmin):
    list_display = ['folio', 'establecimiento', 'satisfaccion_general', 'fecha_creacion']
    list_filter = ['satisfaccion_general', 'establecimiento']
    readonly_fields = ['folio']


@admin.register(Noticia)
class NoticiaAdmin(admin.ModelAdmin):
    list_display = ['titulo', 'fecha_publicacion', 'destacada', 'activa']
    list_filter = ['destacada', 'activa']


@admin.register(Perfil)
class PerfilAdmin(admin.ModelAdmin):
    list_display = ['usuario', 'rol', 'establecimiento', 'telefono']
    list_filter = ['rol', 'establecimiento']
    search_fields = ['usuario__username', 'usuario__first_name', 'usuario__last_name']
