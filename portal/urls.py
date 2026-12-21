from django.urls import path
from . import views

urlpatterns = [
    # Health checks (públicos)
    path('health', views.health, name='health'),
    path('api/health/', views.health, name='api_health'),

    path('', views.inicio, name='inicio'),
    path('establecimientos/', views.establecimientos, name='establecimientos'),
    path('programas/', views.programas, name='programas'),
    path('oirs/', views.solicitud_oirs, name='solicitud_oirs'),
    path('oirs/exito/<str:folio>/', views.oirs_exito, name='oirs_exito'),
    path('consultar-folio/', views.consultar_folio, name='consultar_folio'),
    path('encuesta/', views.encuesta_satisfaccion, name='encuesta_satisfaccion'),
    path('encuesta/exito/<str:folio>/', views.encuesta_exito, name='encuesta_exito'),
    path('noticias/', views.noticias_list, name='noticias'),
    path('noticias/<int:pk>/', views.noticia_detalle, name='noticia_detalle'),
    path('contacto/', views.contacto, name='contacto'),
    path('inscripcion-cesfam/', views.inscripcion_cesfam, name='inscripcion_cesfam'),
    path('horarios-urgencia/', views.horarios_urgencia, name='horarios_urgencia'),
    path('funcionarios/login/', views.login_funcionario, name='login_funcionario'),
    path('funcionarios/logout/', views.logout_funcionario, name='logout_funcionario'),
    path('funcionarios/dashboard/', views.dashboard_funcionario, name='dashboard_funcionario'),

    # Gestión interna
    path('funcionarios/usuarios/', views.usuarios_lista, name='usuarios_lista'),
    path('funcionarios/usuarios/nuevo/', views.usuario_crear, name='usuario_crear'),
    path('funcionarios/usuarios/<int:pk>/editar/', views.usuario_editar, name='usuario_editar'),
    path('funcionarios/usuarios/<int:pk>/activar/', views.usuario_toggle, name='usuario_toggle'),
    path('funcionarios/base-datos/', views.base_datos_demo, name='base_datos_demo'),
    path('funcionarios/oirs/', views.oirs_lista, name='oirs_lista'),
    path('funcionarios/oirs/exportar/', views.oirs_exportar, name='oirs_exportar'),
    path('funcionarios/oirs/<int:pk>/', views.oirs_detalle, name='oirs_detalle'),
    path('funcionarios/encuestas/exportar/', views.encuestas_exportar, name='encuestas_exportar'),
]
