# Resumen ejecutivo

**Proyecto:** Portal de Salud Municipal – Departamento de Salud Municipal (DSM) Padre Las Casas
**Tipo:** Aplicación web Django 5.2 + SQLite, ejecutable en local/LAN y desplegable en AWS.
**Estado:** Funcional, con datos de demostración y verificación automatizada.

## Problema

La comunidad de Padre Las Casas no contaba con un canal único, disponible 24/7, para
consultar la red de CESFAM, conocer programas de salud, presentar solicitudes OIRS
(Oficina de Información, Reclamos y Sugerencias) y evaluar la atención recibida.
El seguimiento de casos dependía de correo y planillas, sin trazabilidad ni plazos visibles.

## Solución

Portal web con dos caras:

1. **Portal ciudadano:** establecimientos, programas, noticias, solicitud OIRS con folio,
   consulta de estado con línea de seguimiento, encuesta de satisfacción (CSAT),
   consulta de folio y canales de contacto.
2. **Panel interno:** dashboard con indicadores, bandeja OIRS con filtros, respuesta y
   cambio de estado, exportación CSV, gestión de usuarios con roles CESFAM/DSM y
   ventana de confirmación al cancelar la creación de un usuario.

## Resultados de la versión actual

| Indicador | Valor |
|---|---|
| Rutas públicas verificadas | 11/11 OK |
| Credenciales de prueba | 4/4 OK |
| Rutas privadas verificadas | 7/7 OK |
| Establecimientos cargados | 6 |
| Programas de salud | 6 |
| Solicitudes OIRS de ejemplo | 8 |
| Encuestas CSAT de ejemplo | 10 (promedio 4,2/5) |
| Pruebas de la verificación automática | 36/36 OK |

## Valor para la gestión

- Trazabilidad de cada caso con folio, estado y plazo legal de 15 días hábiles.
- Alertas visuales de solicitudes vencidas.
- Indicadores para reuniones de equipo: carga por tipo/estado y satisfacción usuaria.
- Exportación a Excel para reportes municipales.
- Funcionamiento sin internet: todos los recursos visuales están incluidos en el proyecto.

## Despliegue

- **Local / respaldo:** `iniciar.bat` (Windows) o `iniciar.sh` (Mac/Linux) → `http://localhost:8000`.
  Esta es la copia de contingencia si la nube falla durante la presentación.
- **AWS:** la subida la realiza el compañero de equipo. El proyecto ya incluye
  `Dockerfile`, `Procfile`, `.ebextensions/` y settings por variables de entorno,
  para que el despliegue no requiera cambios de código.
- **Acceso en red local:** el servidor escucha en `0.0.0.0:8000`; otra PC puede abrir
  `http://IP-DEL-EQUIPO:8000`.

## Conclusión

El portal reemplaza un proceso manual por un flujo digital medible, con plazos,
roles y evidencia. Es portable, verificable y defendible técnicamente: cada decisión
de diseño tiene una justificación funcional y un mecanismo de comprobación.
