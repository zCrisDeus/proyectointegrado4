# Mejoras aplicadas a la página (versión demo)

Estas mejoras se hicieron para que la presentación tenga funcionalidad real que
mostrar, sin depender de AWS.

## 1. Panel de gestión de usuarios

- Listado con búsqueda por nombre, usuario o correo.
- Rol visible (CESFAM/DSM/Admin), establecimiento, estado y último acceso.
- Crear usuario con nombre, apellidos, email, teléfono, rol, establecimiento y
  contraseña inicial.
- Edición de datos y activación/desactivación (no permite desactivar la propia cuenta).
- Los usuarios creados quedan como `is_staff`, con grupo y perfil asignados, y pueden
  entrar al panel.
- Un funcionario CESFAM solo ve los registros de su establecimiento.

## 2. Bandeja OIRS operativa

- Filtros por texto (folio, solicitante, asunto), estado y tipo.
- Paginación y contador de resultados.
- Detalle con datos del solicitante, descripción, plazo y respuesta registrada.
- Formulario para cambiar estado y escribir la respuesta oficial.
- Validación: para marcar **Resuelta** o **Cerrada** se exige respuesta.
- Sello automático de `fecha_respuesta` y `respondido_por`.
- Alerta visual de solicitudes con plazo vencido (15 días hábiles).
- Exportación CSV (UTF-8 con BOM, separador `;`) compatible con Excel.

## 3. Dashboard con indicadores reales

- Tarjetas: total OIRS, pendientes, resueltas/cerradas y satisfacción promedio.
- Accesos rápidos a bandeja OIRS, usuarios y exportación.
- Distribución CSAT (1–5 estrellas) con barras y porcentajes.
- OIRS por estado y por tipo con barras proporcionales.
- Banner de alerta si hay solicitudes vencidas.
- Encuestas recientes y totales de la red.

## 4. Confirmación al cancelar la creación de un usuario

- En el formulario del portal: modal **"¿Seguro que desea cancelar?"** con
  **"No, continuar"** y **"Sí, cancelar"**.
- En el admin de Django: mismo comportamiento sobre el botón "Cancelar" del alta
  de usuarios.
- Accesible: foco inicial en "No, continuar", cierre con `Escape` y clic en el fondo.

## 5. Seguimiento para el ciudadano

- La consulta de folio ahora muestra una **línea de seguimiento**:
  Recibida → En proceso → Resuelta → Cerrada.
- Se muestra el plazo legal y una marca de "Plazo vencido" cuando corresponde.
- La respuesta oficial se visualiza con su autor y fecha.

## 6. Accesibilidad y experiencia

- Enlace "Saltar al contenido principal" oculto: aparece solo al presionar
  `Tab` (navegación por teclado), sin ocupar espacio en la página.
- `main` semántico con `id="contenido"`.
- Etiquetas y mensajes de error consistentes en todos los formularios.
- Estilos de foco visibles y componentes con contraste adecuado.
- Componentes reutilizables: `role-badge`, `user-avatar`, `quick-action`,
  `dsm-progress`, `tracking-steps`.

## 7. Plazo legal calculado automáticamente

- Al crear una solicitud OIRS, `fecha_limite` se calcula sola sumando 15 días
  hábiles (lunes a viernes).
- Antes solo existía en los datos de ejemplo: una solicitud real quedaba sin
  plazo y nunca aparecía como vencida.
- La fecha se muestra en el comprobante y en la consulta pública del folio.
- Configurable a futuro agregando feriados a la función `_sumar_dias_habiles`.

## 8. Páginas de error con la identidad del portal

- `templates/404.html` y `templates/500.html` reutilizan `base.html`.
- Muestran el código, un mensaje claro en español, botón "Volver al inicio",
  acceso a contacto y teléfono de orientación.
- Se activan con `handler404` y `handler500` en `dsm_project/urls.py`.
- Con `DEBUG=False` dejan de mostrarse las pantallas técnicas de Django.

## 9. Aviso de datos de demostración

- Franja delgada sobre el banner: "Portal en demostración: los datos de
  solicitudes y encuestas son ficticios".
- Se controla con `DJANGO_DEMO` (por defecto `1`). En producción: `DJANGO_DEMO=0`.
- Evita que cifras inventadas se presenten como datos reales de la red.
- No aparece al imprimir.

## 10. Verificación automatizada

- Nuevo `verificar_demo.py`: 36 comprobaciones de rutas, credenciales, permisos,
  dashboard, folio, modal del admin, aviso de demo y páginas de error.
- Se puede ejecutar antes de la presentación y entrega un resultado legible.

## Cómo demostrarlo en 3 minutos

1. `python verificar_demo.py` → todo OK.
2. Enviar una OIRS y consultar el folio (seguimiento).
3. Entrar como admin → dashboard → bandeja → responder.
4. Volver a consultar el folio → respuesta visible.
5. Usuarios → Nuevo → Cancelar → aparece el modal → "No, continuar".
