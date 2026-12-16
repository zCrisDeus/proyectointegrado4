"""
Verificación rápida del portal DSM Padre Las Casas.

Recorre las rutas principales con el cliente de pruebas de Django y revisa
que respondan correctamente. Sirve como evidencia para la demo y para
comprobar el estado del sistema antes de una presentación.

Uso:
    python verificar_demo.py
"""
import os
import sys

# Permite ver acentos correctamente en la consola de Windows.
try:
    sys.stdout.reconfigure(encoding='utf-8')
except Exception:  # noqa: BLE001
    pass

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'dsm_project.settings')

import django  # noqa: E402

django.setup()

from django.contrib.auth.models import User  # noqa: E402
from django.template.loader import render_to_string  # noqa: E402
from django.test import Client, RequestFactory, override_settings  # noqa: E402

from portal.models import SolicitudOIRS  # noqa: E402

CREDENCIALES = [
    ('admin', 'AdminDSM2026!', 'Administrador'),
    ('cesfam.conunhueno', 'Conunhueno2026!', 'CESFAM Conunhueno'),
    ('cesfam.barroso', 'Barroso2026!', 'CESFAM Barroso'),
    ('dsm.gestion', 'GestionDSM2026!', 'DSM Gestión'),
]

RUTAS = [
    ('/', 'Inicio'),
    ('/establecimientos/', 'Establecimientos'),
    ('/programas/', 'Programas'),
    ('/oirs/', 'Formulario OIRS'),
    ('/encuesta/', 'Encuesta de satisfacción'),
    ('/consultar-folio/', 'Consulta de folio'),
    ('/noticias/', 'Noticias'),
    ('/contacto/', 'Contacto'),
    ('/funcionarios/login/', 'Login funcionarios'),
    ('/health', 'Health check'),
    ('/api/health/', 'Health check JSON'),
]

RUTAS_PRIVADAS = [
    ('/funcionarios/dashboard/', 'Dashboard'),
    ('/funcionarios/oirs/', 'Bandeja OIRS'),
    ('/funcionarios/oirs/exportar/', 'Exportar OIRS'),
    ('/funcionarios/encuestas/exportar/', 'Exportar encuestas'),
    ('/funcionarios/usuarios/', 'Gestión de usuarios'),
    ('/funcionarios/usuarios/nuevo/', 'Crear usuario'),
    ('/admin/auth/user/add/', 'Admin: crear usuario'),
]

fallos = []


def revisar(ok, etiqueta, detalle=''):
    estado = 'OK   ' if ok else 'FALLA'
    print(f'[{estado}] {etiqueta} {detalle}'.rstrip())
    if not ok:
        fallos.append(etiqueta)


print('=' * 68)
print(' VERIFICACIÓN DEL PORTAL DSM PADRE LAS CASAS')
print('=' * 68)

print('\n1) Rutas públicas')
cliente = Client()
for ruta, nombre in RUTAS:
    try:
        respuesta = cliente.get(ruta)
        revisar(respuesta.status_code == 200, nombre, f'-> {respuesta.status_code}')
    except Exception as error:  # noqa: BLE001
        revisar(False, nombre, f'-> {error}')

print('\n2) Credenciales de funcionarios')
for usuario, clave, nombre in CREDENCIALES:
    cliente = Client()
    ok = cliente.login(username=usuario, password=clave)
    revisar(ok, f'Login {usuario}', f'({nombre})')

print('\n3) Rutas privadas (como admin)')
cliente = Client()
cliente.login(username='admin', password='AdminDSM2026!')
for ruta, nombre in RUTAS_PRIVADAS:
    try:
        respuesta = cliente.get(ruta)
        revisar(respuesta.status_code == 200, nombre, f'-> {respuesta.status_code}')
    except Exception as error:  # noqa: BLE001
        revisar(False, nombre, f'-> {error}')

print('\n4) Detalle de una solicitud OIRS')
solicitud = SolicitudOIRS.objects.first()
if solicitud:
    respuesta = cliente.get(f'/funcionarios/oirs/{solicitud.pk}/')
    revisar(
        respuesta.status_code == 200,
        'Detalle OIRS',
        f'({solicitud.folio}) -> {respuesta.status_code}',
    )
else:
    revisar(False, 'Detalle OIRS', '(no hay solicitudes cargadas)')

print('\n5) Edición de usuario')
usuario = User.objects.filter(username='cesfam.conunhueno').first()
if usuario:
    respuesta = cliente.get(f'/funcionarios/usuarios/{usuario.pk}/editar/')
    revisar(respuesta.status_code == 200, 'Editar usuario', f'-> {respuesta.status_code}')
else:
    revisar(False, 'Editar usuario', '(usuario de prueba no encontrado)')

print('\n6) Contenido del dashboard')
html = cliente.get('/funcionarios/dashboard/').content.decode('utf-8')
for token, nombre in [
    ('Distribución de Satisfacción', 'Gráfico CSAT'),
    ('OIRS por Estado', 'Indicador de estados'),
    ('Bandeja OIRS', 'Acceso rápido a OIRS'),
    ('dsm-progress-bar', 'Barras de progreso'),
]:
    revisar(token in html, nombre)

print('\n7) Ventana de confirmación al cancelar usuario')
html_admin = cliente.get('/admin/auth/user/add/').content.decode('utf-8')
revisar('dsm_cancel_confirm.js' in html_admin, 'JS de confirmación cargado')
revisar('data-dsm-cancel' in html_admin, 'Botón Cancelar con confirmación')

print('\n8) Consulta pública de folio con seguimiento')
if solicitud:
    publico = Client()
    respuesta = publico.post('/consultar-folio/', {'folio': solicitud.folio})
    html_folio = respuesta.content.decode('utf-8')
    revisar(respuesta.status_code == 200, 'Consulta de folio', f'-> {respuesta.status_code}')
    revisar('tracking-steps' in html_folio, 'Línea de seguimiento de estado')
    revisar(solicitud.folio in html_folio, 'Folio consultado visible')
else:
    revisar(False, 'Consulta de folio', '(no hay solicitudes cargadas)')

print('\n9) Aviso de demostración y páginas de error')
portada = Client().get('/').content.decode('utf-8')
revisar(
    'dsm-demo-strip' in portada and 'ficticios' in portada,
    'Aviso de datos de demostración',
)
with override_settings(DEBUG=False):
    pagina_404 = Client().get('/ruta-inexistente/').content.decode('utf-8')
revisar(
    'error-card' in pagina_404 and 'No encontramos esta página' in pagina_404,
    'Página 404 con diseño propio',
)
pagina_500 = render_to_string('500.html', request=RequestFactory().get('/'))
revisar(
    'error-card' in pagina_500 and 'Ocurrió un problema inesperado' in pagina_500,
    'Página 500 con diseño propio',
)

print('\n' + '=' * 68)
if fallos:
    print(f' RESULTADO: {len(fallos)} verificación(es) fallaron:')
    for fallo in fallos:
        print(f'   - {fallo}')
    sys.exit(1)
else:
    print(' RESULTADO: todas las verificaciones pasaron correctamente.')
print('=' * 68)
