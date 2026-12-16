# Documentación final del sistema

## 1. Descripción general

El Portal DSM Padre Las Casas es una aplicación web desarrollada en **Django 5.2**
que digitaliza la entrega de información y la gestión de solicitudes ciudadanas del
Departamento de Salud Municipal. Se compone de un sitio público y un panel interno
protegido por autenticación.

## 2. Arquitectura

```
Navegador (Bootstrap local + Bootstrap Icons + Inter)
        │
        ▼
Django 5.2  ──  portal (vistas, formularios, modelos, URLs)
        │        ├── Sitio público
        │        └── Panel interno (staff)
        ▼
SQLite (db.sqlite3)  ──  respaldo: db_portable.sqlite3
```

- **Patrón:** MVT (Model–View–Template) propio de Django.
- **Frontend:** HTML5 + Bootstrap 5 vendorizado + CSS propio (`static/css/dsm.css`).
  Sin CDN: funciona sin internet.
- **Persistencia:** SQLite, suficiente para un piloto municipal de bajo volumen
  y portable entre equipos sin instalar servidor de base de datos.
- **Configuración:** variables de entorno (`DJANGO_DEBUG`, `DJANGO_SECRET_KEY`,
  `DJANGO_ALLOWED_HOSTS`, `DJANGO_CSRF_ORIGINS`, `DJANGO_SECURE_COOKIES`).

## 3. Módulos funcionales

### 3.1 Sitio público

| Módulo | Ruta | Descripción |
|---|---|---|
| Inicio | `/` | Hero, accesos rápidos, indicadores, establecimientos, programas y noticias |
| Establecimientos | `/establecimientos/` | Red CESFAM, CECOSF, SAR y DSM con dirección, teléfono y horario |
| Programas | `/programas/` | Programas de salud con público objetivo y descripción |
| Solicitud OIRS | `/oirs/` | Formulario con validación y generación de folio único |
| Consulta de folio | `/consultar-folio/` | Estado, respuesta y línea de seguimiento del caso |
| Encuesta CSAT | `/encuesta/` | Evaluación de 5 dimensiones y datos demográficos |
| Noticias | `/noticias/`, `/noticias/<id>/` | Comunicados del DSM |
| Contacto | `/contacto/` | Canales y formulario de contacto |
| Accesibilidad | Todo el sitio | Skip-link, foco visible, alto contraste, tamaño de texto, modo oscuro |

### 3.2 Panel interno

| Módulo | Ruta | Roles | Descripción |
|---|---|---|---|
| Login | `/funcionarios/login/` | Público | Autenticación con credenciales de prueba rellenables |
| Dashboard | `/funcionarios/dashboard/` | Staff | Indicadores, accesos rápidos, distribución CSAT y por estado/tipo |
| Bandeja OIRS | `/funcionarios/oirs/` | Staff | Filtros por texto, estado y tipo; paginación; alerta de vencidas |
| Detalle OIRS | `/funcionarios/oirs/<id>/` | Staff | Datos del solicitante, respuesta oficial y cambio de estado |
| Exportar OIRS | `/funcionarios/oirs/exportar/` | Staff | CSV compatible con Excel (UTF-8 con BOM, separador `;`) |
| Exportar encuestas | `/funcionarios/encuestas/exportar/` | Staff | CSV de satisfacción con promedios y comentarios |
| Usuarios | `/funcionarios/usuarios/` | Superusuario | Listado, búsqueda y activación/desactivación |
| Crear usuario | `/funcionarios/usuarios/nuevo/` | Superusuario | Datos personales, rol CESFAM/DSM y contraseña inicial |
| Editar usuario | `/funcionarios/usuarios/<id>/editar/` | Superusuario | Actualización de datos y perfil |
| Admin Django | `/admin/` | Superusuario | Administración completa y confirmación al cancelar un usuario |

### 3.3 Separación de roles

- **DSM:** ve todas las solicitudes y encuestas.
- **CESFAM:** ve únicamente los registros de su establecimiento
  (`_filtrar_por_establecimiento`).
- **Superusuario:** además administra usuarios y accede al admin.

## 4. Modelo de datos

| Modelo | Campos principales | Propósito |
|---|---|---|
| `Establecimiento` | nombre, tipo, dirección, teléfono, horario, activo | Red asistencial |
| `Programa` | nombre, descripción, icono, color, público objetivo | Oferta programática |
| `Noticia` | título, bajada, contenido, destacada, fecha | Comunicaciones |
| `SolicitudOIRS` | folio, tipo, estado, canal, datos del solicitante, asunto, descripción, respuesta, fechas | Casos ciudadanos |
| `EncuestaSatisfaccion` | folio, establecimiento, 5 dimensiones 1–5, datos demográficos, comentario | Calidad percibida |
| `Perfil` | usuario (1:1), rol, establecimiento, teléfono | Rol funcional del funcionario |

Reglas relevantes:

- El **folio** se genera automáticamente y es único (`OIRS-AAAAAM-XXXXXX`).
- La **fecha límite** se calcula a 15 días hábiles desde el ingreso.
- Una solicitud con plazo superado y sin resolver se marca como **vencida**
  (propiedad `esta_vencida`).
- Al pasar a **Resuelta** o **Cerrada** se exige respuesta y se registra
  `fecha_respuesta` (validado en `RespuestaOIRSForm`).

## 5. Flujos principales

### 5.1 Ciudadano presenta una solicitud

1. Ingresa a `/oirs/` y completa el formulario.
2. El sistema valida campos obligatorios y formato de RUT/email/teléfono.
3. Se crea la solicitud en estado **Recibida** con folio y plazo.
4. Se muestra el folio para seguimiento.

### 5.2 Ciudadano consulta su caso

1. Ingresa el folio en `/consultar-folio/`.
2. Ve tipo, estado, fechas, plazo y respuesta (si existe).
3. La línea de seguimiento muestra el avance: Recibida → En proceso → Resuelta → Cerrada.

### 5.3 Funcionario gestiona el caso

1. Inicia sesión en `/funcionarios/login/`.
2. En la bandeja filtra por estado, tipo o texto.
3. Abre el detalle, actualiza estado y escribe la respuesta oficial.
4. Al resolver/cerrar, el sistema exige respuesta y sella la fecha.
5. Exporta el listado a CSV para reportes.

### 5.4 Administrador crea un funcionario

1. Entra a **Usuarios → Nuevo usuario**.
2. Completa datos, rol, establecimiento y contraseña.
3. Si presiona **Cancelar**, aparece la ventana **"¿Seguro que desea cancelar?"**
   con las opciones **"No, continuar"** y **"Sí, cancelar"**.
4. Al guardar, el usuario queda activo, con `is_staff=True`, grupo y perfil asignados.

## 6. Instalación y ejecución

### 6.1 Local (Windows)

```bat
iniciar.bat
```

Abre `http://localhost:8000`. El script crea el entorno virtual, instala
dependencias, aplica migraciones y levanta el servidor.

### 6.2 Local (Mac/Linux)

```bash
bash iniciar.sh
```

### 6.3 Manual

```bash
python -m venv .venv
.venv\Scripts\activate        # Windows
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_datos   # datos de demostración (idempotente)
python manage.py runserver 0.0.0.0:8000
```

### 6.4 Verificación

```bash
python verificar_demo.py
```

Comprueba rutas, credenciales, permisos, dashboard, folio y confirmación del admin.
Código de salida `0` si todo está correcto.

## 7. Credenciales de demostración

| Usuario | Contraseña | Rol |
|---|---|---|
| `admin` | `AdminDSM2026!` | Administrador |
| `cesfam.conunhueno` | `Conunhueno2026!` | CESFAM Conunhueno |
| `cesfam.barroso` | `Barroso2026!` | CESFAM Barroso |
| `dsm.gestion` | `GestionDSM2026!` | DSM |

> Cambiar estas claves antes de un uso real. En producción, definir
> `DJANGO_SECRET_KEY` y `DJANGO_DEBUG=0`.

## 8. Estructura del repositorio

```
Proyecto integrado/
├── dsm_project/          # settings, urls, wsgi
├── portal/               # app principal
│   ├── models.py         # 6 modelos
│   ├── views.py          # sitio público + panel interno
│   ├── forms.py          # validaciones y formularios
│   ├── urls.py
│   ├── management/commands/seed_datos.py
│   └── migrations/
├── templates/            # base.html, portal/, admin/
├── static/               # css, js, vendor (Bootstrap, iconos, fuente)
├── documentacion/        # este paquete
├── Dockerfile, Procfile, .ebextensions/
├── iniciar.bat / iniciar.sh
├── verificar_demo.py
├── requirements.txt / requirements-prod.txt
└── LEEME_PRIMERO.txt
```

## 9. Limitaciones conocidas y evolución

- SQLite no soporta alta concurrencia de escritura; para producción masiva migrar
  a PostgreSQL (Django solo requiere cambiar `DATABASES`).
- El correo de notificación no está configurado; el folio se entrega en pantalla.
- No hay autenticación de dos factores para funcionarios.
- La encuesta es anónima respecto del usuario web, pero guarda datos demográficos.

Estas limitaciones están cubiertas en el plan de mantención y en la hoja de ruta.

## 10. Conclusión

La documentación describe un sistema completo, coherente y verificable: modelo de
datos, roles, flujos, instalación, operación y evolución. Cada funcionalidad puede
demostrarse en vivo y cada afirmación técnica puede comprobarse con el código o con
`verificar_demo.py`.
