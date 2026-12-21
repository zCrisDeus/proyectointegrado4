import csv
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.models import User
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from django.core.paginator import Paginator
from django.http import JsonResponse, HttpResponse
from django.db.models import Avg, Count, Q
from django.utils import timezone
from django.views.decorators.http import require_POST
from .models import (
    Establecimiento, Programa, SolicitudOIRS,
    EncuestaSatisfaccion, Noticia, Perfil
)
from .forms import (
    SolicitudOIRSForm, EncuestaSatisfaccionForm, ConsultaFolioForm,
    UsuarioCreacionForm, UsuarioEdicionForm, RespuestaOIRSForm,
)


def health(request):
    """Health check público: verifica que la BD responda y devuelve HTTP 200."""
    total_establecimientos = Establecimiento.objects.count()
    return JsonResponse({
        'status': 'ok',
        'service': 'DSM Padre Las Casas',
        'database': 'ok',
        'establecimientos': total_establecimientos,
    })


def inicio(request):
    """Página principal del portal DSM."""
    establecimientos = Establecimiento.objects.filter(activo=True)
    programas = Programa.objects.filter(activo=True)[:6]
    noticias = Noticia.objects.filter(activa=True)[:4]

    # Estadísticas
    total_solicitudes = SolicitudOIRS.objects.count()
    total_encuestas = EncuestaSatisfaccion.objects.count()
    promedio_satisfaccion = EncuestaSatisfaccion.objects.aggregate(
        avg=Avg('satisfaccion_general')
    )['avg'] or 0

    context = {
        'establecimientos': establecimientos,
        'programas': programas,
        'noticias': noticias,
        'total_solicitudes': total_solicitudes,
        'total_encuestas': total_encuestas,
        'total_establecimientos': establecimientos.count(),
        'promedio_satisfaccion': round(promedio_satisfaccion, 1),
    }
    return render(request, 'portal/inicio.html', context)


def establecimientos(request):
    """Vista de establecimientos de salud."""
    lista = Establecimiento.objects.filter(activo=True)
    return render(request, 'portal/establecimientos.html', {
        'establecimientos': lista,
    })


def programas(request):
    """Vista de programas de salud."""
    lista = Programa.objects.filter(activo=True)
    return render(request, 'portal/programas.html', {
        'programas': lista,
    })


def solicitud_oirs(request):
    """Formulario de Solicitud OIRS."""
    if request.method == 'POST':
        form = SolicitudOIRSForm(request.POST)
        if form.is_valid():
            solicitud = form.save()
            messages.success(
                request,
                f'Su solicitud ha sido registrada exitosamente. '
                f'Su número de folio es: <strong>{solicitud.folio}</strong>. '
                f'Tiene un plazo de respuesta de 15 días hábiles.',
            )
            return redirect('oirs_exito', folio=solicitud.folio)
    else:
        form = SolicitudOIRSForm()
    return render(request, 'portal/oirs_formulario.html', {'form': form})


def oirs_exito(request, folio):
    """Confirmación de OIRS enviada."""
    solicitud = get_object_or_404(SolicitudOIRS, folio=folio)
    return render(request, 'portal/oirs_exito.html', {'solicitud': solicitud})


def consultar_folio(request):
    """Consulta de estado de folio OIRS."""
    solicitud = None
    form = ConsultaFolioForm()
    if request.method == 'POST':
        form = ConsultaFolioForm(request.POST)
        if form.is_valid():
            folio = form.cleaned_data['folio'].strip().upper()
            try:
                solicitud = SolicitudOIRS.objects.get(folio=folio)
            except SolicitudOIRS.DoesNotExist:
                messages.error(request, f'No se encontró una solicitud con folio "{folio}".')
    return render(request, 'portal/consultar_folio.html', {
        'form': form,
        'solicitud': solicitud,
    })


def encuesta_satisfaccion(request):
    """Formulario de encuesta de satisfacción."""
    if request.method == 'POST':
        form = EncuestaSatisfaccionForm(request.POST)
        if form.is_valid():
            encuesta = form.save()
            messages.success(
                request,
                f'¡Gracias por evaluar nuestro servicio! Folio: <strong>{encuesta.folio}</strong>'
            )
            return redirect('encuesta_exito', folio=encuesta.folio)
    else:
        form = EncuestaSatisfaccionForm()
    return render(request, 'portal/encuesta.html', {'form': form})


def encuesta_exito(request, folio):
    """Confirmación de encuesta enviada."""
    encuesta = get_object_or_404(EncuestaSatisfaccion, folio=folio)
    return render(request, 'portal/encuesta_exito.html', {'encuesta': encuesta})


def noticias_list(request):
    """Listado de noticias."""
    lista = Noticia.objects.filter(activa=True)
    return render(request, 'portal/noticias.html', {'noticias': lista})


def noticia_detalle(request, pk):
    """Detalle de noticia."""
    noticia = get_object_or_404(Noticia, pk=pk, activa=True)
    return render(request, 'portal/noticia_detalle.html', {'noticia': noticia})


def contacto(request):
    """Página de contacto."""
    establecimientos_list = Establecimiento.objects.filter(activo=True)
    return render(request, 'portal/contacto.html', {
        'establecimientos': establecimientos_list,
    })


def inscripcion_cesfam(request):
    """Información sobre inscripción en CESFAM."""
    establecimientos_list = Establecimiento.objects.filter(activo=True, tipo='CESFAM')
    return render(request, 'portal/inscripcion_cesfam.html', {
        'establecimientos': establecimientos_list,
    })


def horarios_urgencia(request):
    """Horarios de establecimientos y urgencia SAR."""
    establecimientos_list = Establecimiento.objects.filter(activo=True)
    return render(request, 'portal/horarios_urgencia.html', {
        'establecimientos': establecimientos_list,
    })


# --- Funcionarios ---
def login_funcionario(request):
    """Login de funcionarios."""
    if request.user.is_authenticated:
        return redirect('dashboard_funcionario')
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f'Bienvenido/a, {user.get_full_name() or user.username}')
            return redirect('dashboard_funcionario')
    else:
        form = AuthenticationForm()
    return render(request, 'portal/login.html', {'form': form})


def logout_funcionario(request):
    logout(request)
    messages.info(request, 'Ha cerrado sesión correctamente.')
    return redirect('inicio')


def _solo_superusuario(user):
    return user.is_authenticated and user.is_superuser


def _es_funcionario(user):
    return user.is_authenticated and user.is_staff


def _perfil_de(user):
    try:
        return user.perfil
    except Perfil.DoesNotExist:
        return None


def _filtrar_por_establecimiento(queryset, user):
    """Un funcionario CESFAM solo ve los registros de su establecimiento."""
    perfil = _perfil_de(user)
    if perfil and perfil.rol == 'CESFAM' and perfil.establecimiento_id:
        return queryset.filter(establecimiento_id=perfil.establecimiento_id)
    return queryset


@login_required
def dashboard_funcionario(request):
    """Dashboard de funcionarios con indicadores y gráficos."""
    solicitudes = _filtrar_por_establecimiento(SolicitudOIRS.objects.all(), request.user)
    encuestas = _filtrar_por_establecimiento(EncuestaSatisfaccion.objects.all(), request.user)

    total_oirs = solicitudes.count()
    oirs_pendientes = solicitudes.filter(estado='RECIBIDA').count()
    oirs_en_proceso = solicitudes.filter(estado='EN_PROCESO').count()
    oirs_resueltas = solicitudes.filter(estado__in=['RESUELTA', 'CERRADA']).count()
    oirs_vencidas = solicitudes.filter(
        fecha_limite__lt=timezone.localdate()
    ).exclude(estado__in=['RESUELTA', 'CERRADA']).count()

    total_encuestas = encuestas.count()
    promedio_satisfaccion = encuestas.aggregate(
        avg=Avg('satisfaccion_general')
    )['avg'] or 0

    solicitudes_recientes = solicitudes.select_related('establecimiento').order_by(
        '-fecha_creacion'
    )[:10]
    encuestas_recientes = encuestas.select_related('establecimiento').order_by(
        '-fecha_creacion'
    )[:10]

    # Distribución por tipo OIRS
    oirs_por_tipo = list(
        solicitudes.values('tipo').annotate(total=Count('id')).order_by('-total')
    )
    tipos = dict(SolicitudOIRS.TIPOS)
    for item in oirs_por_tipo:
        item['etiqueta'] = tipos.get(item['tipo'], item['tipo'])
        item['porcentaje'] = round(item['total'] * 100 / total_oirs, 1) if total_oirs else 0

    # Distribución por estado OIRS
    conteo_estados = {
        fila['estado']: fila['total']
        for fila in solicitudes.values('estado').annotate(total=Count('id'))
    }
    oirs_por_estado = [
        {
            'codigo': codigo,
            'etiqueta': etiqueta,
            'total': conteo_estados.get(codigo, 0),
            'porcentaje': round(conteo_estados.get(codigo, 0) * 100 / total_oirs, 1)
            if total_oirs else 0,
        }
        for codigo, etiqueta in SolicitudOIRS.ESTADOS
    ]

    # Distribución de satisfacción general (1 a 5)
    conteo_csat = {
        fila['satisfaccion_general']: fila['total']
        for fila in encuestas.values('satisfaccion_general').annotate(total=Count('id'))
    }
    csat_distribucion = [
        {
            'valor': valor,
            'total': conteo_csat.get(valor, 0),
            'porcentaje': round(conteo_csat.get(valor, 0) * 100 / total_encuestas, 1)
            if total_encuestas else 0,
        }
        for valor in range(1, 6)
    ]

    context = {
        'total_oirs': total_oirs,
        'oirs_pendientes': oirs_pendientes,
        'oirs_en_proceso': oirs_en_proceso,
        'oirs_resueltas': oirs_resueltas,
        'oirs_vencidas': oirs_vencidas,
        'total_encuestas': total_encuestas,
        'promedio_satisfaccion': round(promedio_satisfaccion, 1),
        'solicitudes_recientes': solicitudes_recientes,
        'encuestas_recientes': encuestas_recientes,
        'oirs_por_tipo': oirs_por_tipo,
        'oirs_por_estado': oirs_por_estado,
        'csat_distribucion': csat_distribucion,
        'total_establecimientos': Establecimiento.objects.filter(activo=True).count(),
    }
    return render(request, 'portal/dashboard.html', context)


# --- Gestión de usuarios (solo administrador) ---
@login_required
@user_passes_test(_solo_superusuario, login_url='login_funcionario')
def usuarios_lista(request):
    q = request.GET.get('q', '').strip()
    sort_param = request.GET.get('sort', '')
    direction = request.GET.get('dir', 'asc')
    sort_options = {'usuario', 'nombre', 'rol', 'establecimiento', 'estado', 'ultimo_acceso'}
    # Orden efectivo (por defecto usuario asc), pero el indicador visual solo se muestra
    # cuando el usuario selecciona explícitamente una columna.
    sort = sort_param if sort_param in sort_options else 'usuario'
    sort_selected = sort_param in sort_options
    if direction not in ('asc', 'desc'):
        direction = 'asc'

    usuarios = User.objects.select_related('perfil', 'perfil__establecimiento')
    if q:
        usuarios = usuarios.filter(
            Q(username__icontains=q)
            | Q(first_name__icontains=q)
            | Q(last_name__icontains=q)
            | Q(email__icontains=q)
        )

    # Jerarquía de roles (mayor a menor poder). Se incluye superusuario como máximo nivel.
    rol_rank = {
        'ADMIN': 0,
        'ADMINISTRADOR': 0,
        'SUPERUSER': 0,
        'DSM': 1,
        'CESFAM': 2,
        'GERENTE': 3,
        'SUPERVISOR': 4,
        'FUNCIONARIO': 5,
        'CIUDADANO': 6,
        'CLIENTE': 7,
    }

    def apellido_key(u):
        nombre = (u.get_full_name() or '').strip()
        if not nombre:
            return (u.username or '').lower()
        partes = [p for p in nombre.split() if p]
        apellido = partes[-1] if partes else nombre
        return (apellido.lower(), nombre.lower())

    def rol_key(u):
        if u.is_superuser:
            return (0, '')
        perfil = getattr(u, 'perfil', None)
        if not perfil or not perfil.rol:
            return (99, '')
        rol = (perfil.rol or '').upper()
        return (rol_rank.get(rol, 50), perfil.get_rol_display().lower())

    def establecimiento_key(u):
        perfil = getattr(u, 'perfil', None)
        if perfil and perfil.establecimiento:
            return (0, perfil.establecimiento.nombre.lower())
        return (1, '')  # sin establecimiento al final en orden ascendente

    def estado_key(u):
        # Activos arriba, inactivos abajo; dentro de cada grupo orden alfabético.
        nombre = (u.get_full_name() or u.username or '').lower()
        return (0 if u.is_active else 1, nombre)

    def ultimo_acceso_key(u):
        # None (nunca) se trata como el más antiguo.
        if u.last_login:
            return (0, u.last_login)
        return (0, None)

    usuarios = list(usuarios)

    if sort == 'usuario':
        usuarios.sort(key=lambda u: (u.username or '').lower(), reverse=(direction == 'desc'))
    elif sort == 'nombre':
        usuarios.sort(key=apellido_key, reverse=(direction == 'desc'))
    elif sort == 'rol':
        usuarios.sort(key=rol_key, reverse=(direction == 'desc'))
    elif sort == 'establecimiento':
        usuarios.sort(key=establecimiento_key, reverse=(direction == 'desc'))
    elif sort == 'estado':
        # "asc" = orden normal solicitado: activos arriba, inactivos abajo, alfabético dentro del grupo.
        usuarios.sort(key=estado_key, reverse=(direction == 'desc'))
    elif sort == 'ultimo_acceso':
        # "asc" = más antiguo al más nuevo (los que nunca ingresaron quedan primero).
        usuarios.sort(
            key=lambda u: (u.last_login is not None, u.last_login.timestamp() if u.last_login else 0),
            reverse=(direction == 'desc'),
        )

    total = len(usuarios)
    paginator = Paginator(usuarios, 12)
    page_obj = paginator.get_page(request.GET.get('page'))
    return render(request, 'portal/usuarios_lista.html', {
        'page_obj': page_obj,
        'q': q,
        'total': total,
        'sort': sort,
        'dir': direction,
        'sort_selected': sort_selected,
    })


@login_required
@user_passes_test(_solo_superusuario, login_url='login_funcionario')
def usuario_crear(request):
    if request.method == 'POST':
        form = UsuarioCreacionForm(request.POST)
        if form.is_valid():
            usuario = form.save()
            messages.success(
                request,
                f'Usuario "{usuario.username}" creado correctamente con el rol '
                f'{usuario.perfil.get_rol_display()}.',
            )
            return redirect('usuarios_lista')
    else:
        form = UsuarioCreacionForm()
    return render(request, 'portal/usuario_form.html', {
        'form': form,
        'modo': 'crear',
    })


@login_required
@user_passes_test(_solo_superusuario, login_url='login_funcionario')
def usuario_editar(request, pk):
    usuario = get_object_or_404(User, pk=pk)
    if request.method == 'POST':
        form = UsuarioEdicionForm(request.POST, instance=usuario)
        if form.is_valid():
            if usuario == request.user and not form.cleaned_data['is_active']:
                form.add_error('is_active', 'No puede desactivar su propio usuario.')
            else:
                form.save()
                messages.success(
                    request, f'Usuario "{usuario.username}" actualizado correctamente.'
                )
                return redirect('usuarios_lista')
    else:
        form = UsuarioEdicionForm(instance=usuario)
    return render(request, 'portal/usuario_form.html', {
        'form': form,
        'modo': 'editar',
        'usuario_obj': usuario,
    })


@login_required
@user_passes_test(_solo_superusuario, login_url='login_funcionario')
@require_POST
def usuario_toggle(request, pk):
    usuario = get_object_or_404(User, pk=pk)
    if usuario == request.user:
        messages.error(request, 'No puede desactivar su propio usuario.')
    else:
        usuario.is_active = not usuario.is_active
        usuario.save(update_fields=['is_active'])
        estado = 'activado' if usuario.is_active else 'desactivado'
        messages.success(request, f'Usuario "{usuario.username}" {estado} correctamente.')
    return redirect('usuarios_lista')


# --- Vista de base de datos (solo presentación / admin) ---
@login_required
@user_passes_test(_solo_superusuario, login_url='login_funcionario')
def base_datos_demo(request):
    """Vista de solo lectura de la base de datos para demostración (solo admin)."""
    tabla = request.GET.get('tabla', 'oirs')
    tablas = [
        ('oirs', 'Solicitudes OIRS'),
        ('encuestas', 'Encuestas CSAT'),
        ('establecimientos', 'Establecimientos'),
        ('programas', 'Programas'),
        ('noticias', 'Noticias'),
        ('usuarios', 'Usuarios'),
    ]
    tablas_validas = {k for k, _ in tablas}
    if tabla not in tablas_validas:
        tabla = 'oirs'

    objetos = []
    if tabla == 'oirs':
        objetos = SolicitudOIRS.objects.select_related('establecimiento').order_by('-fecha_creacion')
    elif tabla == 'encuestas':
        objetos = EncuestaSatisfaccion.objects.select_related('establecimiento').order_by('-fecha_creacion')
    elif tabla == 'establecimientos':
        objetos = Establecimiento.objects.all().order_by('nombre')
    elif tabla == 'programas':
        objetos = Programa.objects.all().order_by('nombre')
    elif tabla == 'noticias':
        objetos = Noticia.objects.all().order_by('-fecha_publicacion')
    elif tabla == 'usuarios':
        objetos = User.objects.select_related('perfil', 'perfil__establecimiento').order_by('username')

    conteos = {
        'oirs': SolicitudOIRS.objects.count(),
        'encuestas': EncuestaSatisfaccion.objects.count(),
        'establecimientos': Establecimiento.objects.count(),
        'programas': Programa.objects.count(),
        'noticias': Noticia.objects.count(),
        'usuarios': User.objects.count(),
    }
    return render(request, 'portal/db_demo.html', {
        'tabla_activa': tabla,
        'tablas': tablas,
        'objetos': objetos,
        'conteos': conteos,
    })


# --- Gestión de solicitudes OIRS ---
@login_required
@user_passes_test(_es_funcionario, login_url='login_funcionario')
def oirs_lista(request):
    solicitudes = _filtrar_por_establecimiento(
        SolicitudOIRS.objects.select_related('establecimiento').order_by('-fecha_creacion'),
        request.user,
    )
    estado = request.GET.get('estado', '').strip()
    tipo = request.GET.get('tipo', '').strip()
    q = request.GET.get('q', '').strip()
    if estado:
        solicitudes = solicitudes.filter(estado=estado)
    if tipo:
        solicitudes = solicitudes.filter(tipo=tipo)
    if q:
        solicitudes = solicitudes.filter(
            Q(folio__icontains=q)
            | Q(nombre_solicitante__icontains=q)
            | Q(asunto__icontains=q)
        )
    total = solicitudes.count()
    paginator = Paginator(solicitudes, 15)
    page_obj = paginator.get_page(request.GET.get('page'))
    return render(request, 'portal/oirs_lista.html', {
        'page_obj': page_obj,
        'total': total,
        'estado': estado,
        'tipo': tipo,
        'q': q,
        'estados': SolicitudOIRS.ESTADOS,
        'tipos': SolicitudOIRS.TIPOS,
    })


@login_required
@user_passes_test(_es_funcionario, login_url='login_funcionario')
def oirs_detalle(request, pk):
    solicitudes = _filtrar_por_establecimiento(SolicitudOIRS.objects.all(), request.user)
    solicitud = get_object_or_404(solicitudes, pk=pk)
    if request.method == 'POST':
        form = RespuestaOIRSForm(request.POST, instance=solicitud)
        if form.is_valid():
            solicitud = form.save(commit=False)
            if solicitud.estado in ('RESUELTA', 'CERRADA') and not solicitud.fecha_respuesta:
                solicitud.fecha_respuesta = timezone.now()
            solicitud.save()
            messages.success(
                request, f'Solicitud {solicitud.folio} actualizada correctamente.'
            )
            return redirect('oirs_detalle', pk=solicitud.pk)
    else:
        form = RespuestaOIRSForm(instance=solicitud)
    return render(request, 'portal/oirs_detalle.html', {
        'solicitud': solicitud,
        'form': form,
    })


@login_required
@user_passes_test(_es_funcionario, login_url='login_funcionario')
def oirs_exportar(request):
    solicitudes = _filtrar_por_establecimiento(
        SolicitudOIRS.objects.select_related('establecimiento').order_by('-fecha_creacion'),
        request.user,
    )
    response = HttpResponse(content_type='text/csv; charset=utf-8')
    response['Content-Disposition'] = 'attachment; filename="solicitudes_oirs.csv"'
    response.write('\ufeff')  # BOM para que Excel reconozca los acentos
    writer = csv.writer(response, delimiter=';')
    writer.writerow([
        'Folio', 'Tipo', 'Estado', 'Canal', 'Solicitante', 'RUT', 'Email',
        'Teléfono', 'Establecimiento', 'Asunto', 'Descripción', 'Respuesta',
        'Respondido por', 'Fecha creación', 'Fecha límite', 'Fecha respuesta',
    ])
    for s in solicitudes:
        writer.writerow([
            s.folio, s.get_tipo_display(), s.get_estado_display(), s.get_canal_display(),
            s.nombre_solicitante, s.rut_solicitante, s.email_solicitante,
            s.telefono_solicitante, s.establecimiento or '',
            s.asunto, s.descripcion, s.respuesta, s.respondido_por,
            s.fecha_creacion.strftime('%d/%m/%Y %H:%M') if s.fecha_creacion else '',
            s.fecha_limite.strftime('%d/%m/%Y') if s.fecha_limite else '',
            s.fecha_respuesta.strftime('%d/%m/%Y %H:%M') if s.fecha_respuesta else '',
        ])
    return response


@login_required
@user_passes_test(_es_funcionario, login_url='login_funcionario')
def encuestas_exportar(request):
    encuestas = _filtrar_por_establecimiento(
        EncuestaSatisfaccion.objects.select_related('establecimiento').order_by(
            '-fecha_creacion'
        ),
        request.user,
    )
    response = HttpResponse(content_type='text/csv; charset=utf-8')
    response['Content-Disposition'] = 'attachment; filename="encuestas_satisfaccion.csv"'
    response.write('\ufeff')
    writer = csv.writer(response, delimiter=';')
    writer.writerow([
        'Folio', 'Establecimiento', 'Trato personal', 'Tiempo de espera',
        'Información recibida', 'Infraestructura', 'Satisfacción general',
        'Promedio', 'Rango de edad', 'Género', 'Pueblo originario',
        'Comentario', 'Fecha',
    ])
    for e in encuestas:
        writer.writerow([
            e.folio, e.establecimiento or '',
            e.trato_personal, e.tiempo_espera, e.informacion_recibida,
            e.infraestructura, e.satisfaccion_general,
            round(e.promedio, 2), e.rango_edad, e.get_genero_display(),
            'Sí' if e.pueblo_originario else 'No', e.comentario,
            e.fecha_creacion.strftime('%d/%m/%Y %H:%M') if e.fecha_creacion else '',
        ])
    return response


# ==================== PÁGINAS DE ERROR ====================

def error_404(request, exception=None):
    """Página 404 con la identidad visual del portal."""
    return render(request, '404.html', status=404)


def error_500(request):
    """Página 500 con la identidad visual del portal."""
    return render(request, '500.html', status=500)
