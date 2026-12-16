# Estándares de calidad, accesibilidad y seguridad

Este documento responde al criterio **4.1.2.3 (estándares y claridad)** y entrega
evidencia concreta de las decisiones aplicadas.

## 1. Estándares técnicos

| Estándar | Aplicación en el proyecto |
|---|---|
| **HTML5 semántico** | `header`, `nav`, `main`, `section`, `footer`; un solo `h1` por página |
| **CSS3 / Bootstrap 5** | Variables CSS, grid responsive, componentes accesibles |
| **Django 5.2 LTS-like** | ORM, migraciones versionadas, CSRF, validación en servidor |
| **PEP 8** | Nombres en snake_case, imports ordenados, funciones pequeñas |
| **WCAG 2.1 AA (objetivo)** | Contraste, foco visible, texto alternativo, navegación por teclado |
| **Ley 20.422** | Accesibilidad e inclusión de personas con discapacidad |
| **Ley 20.584** | Derechos del paciente; plazo de respuesta OIRS (15 días hábiles) |
| **Ley 19.628 y Ley 21.719** | Tratamiento de datos personales y minimización |
| **Ley 21.180** | Transformación digital del Estado y interoperabilidad |

## 2. Accesibilidad implementada

- **Skip-link** "Saltar al contenido principal" al inicio del `body`, visible
  solo al navegar con `Tab` (no ocupa espacio en uso normal).
- **Foco visible** en enlaces, botones y campos (`:focus-visible`).
- **Contraste** de textos sobre fondos azul/verde conforme a proporciones AA.
- **Modo alto contraste** y **modo oscuro** con persistencia en `localStorage`.
- **Control de tamaño de texto** (A− / A / A+).
- **Etiquetas explícitas** (`label for`) en todos los formularios.
- **Mensajes de error** asociados al campo y visibles con `invalid-feedback`.
- **Iconos decorativos** con `aria-hidden`; los funcionales con texto o `title`.
- **Modales** con `role="dialog"`, `aria-modal`, foco inicial y cierre con `Escape`.
- **Tablas** con encabezados `th` y versión responsive.
- **Navegación por teclado** en menú, formularios y paginación.

## 3. Seguridad

| Riesgo | Control |
|---|---|
| Acceso no autorizado al panel | `@login_required` + `user_passes_test` |
| Escalada de privilegios | Perfil CESFAM/DSM y validación en servidor |
| CSRF | Token en todos los formularios y middleware activo |
| Inyección SQL | ORM parametrizado; sin SQL concatenado |
| XSS | Escape automático de plantillas Django |
| Fuerza bruta | Contraseñas con validadores de Django (longitud, similitud, comunes, numéricas) |
| Exposición de configuración | Secretos por variables de entorno; `DEBUG=0` en producción |
| Cookies en HTTP | `Secure` automático en producción (`DJANGO_SECURE_COOKIES`) |
| Datos de demo en producción | `DJANGO_SEED_DEMO=0` desactiva la carga masiva |
| Fuga de datos entre establecimientos | Filtro por establecimiento en todas las consultas del panel |

## 4. Claridad y mantenibilidad del código

- Nombres de modelos, campos y rutas en español, alineados al dominio OIRS.
- Vistas con docstring de una línea y responsabilidad única.
- Formularios separados (`forms.py`) con validaciones explícitas y mensajes en español.
- Helpers reutilizables: `_perfil_de`, `_filtrar_por_establecimiento`,
  `_solo_superusuario`, `_es_funcionario`.
- Plantillas parciales (`_form_field.html`) para no repetir markup de campos.
- Comando `seed_datos` idempotente para reproducir la demo.
- `verificar_demo.py` como prueba de humo repetible.
- Sin dependencias externas en el frontend: assets locales versionados.

## 5. Consistencia visual

- Paleta institucional única (azules, verde, rojo, naranja) en variables CSS.
- Tipografía Inter local, pesos 400–800.
- Radios, sombras y transiciones homogéneas.
- Componentes reutilizables: `btn-dsm-primary`, `btn-dsm-outline`, `form-container`,
  `stat-card`, `status-badge`, `quick-action`, `role-badge`.
- Estados de solicitud con el mismo color en portal público y panel interno.

## 6. Evidencia de cumplimiento

```bash
python manage.py check          # 0 issues
python manage.py showmigrations # migraciones aplicadas
python verificar_demo.py        # 36 verificaciones OK
```

Capturas sugeridas para el informe: inicio, formulario OIRS, consulta de folio con
seguimiento, dashboard, bandeja OIRS, gestión de usuarios y modal de cancelación.

## 7. Brechas y plan de mejora

| Brecha | Acción |
|---|---|
| Sin auditoría formal WCAG | Evaluar con axe DevTools y lector de pantalla (NVDA) |
| Sin 2FA | Incorporar TOTP para administradores |
| Sin pruebas unitarias formales | Migrar la verificación a `pytest-django` con cobertura |
| Sin internacionalización completa | Activar `LocaleMiddleware` y archivos `.po` |
| Sin política de retención de datos | Definir plazo y purga automática de encuestas |
