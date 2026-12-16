# Funcionalidades recomendadas (siguientes pasos)

Ordenadas por impacto en la operación y esfuerzo de implementación.

## Alta prioridad (impacto inmediato)

1. **Notificación por correo**
   Enviar el folio al crear la solicitud y avisar cuando se responda. Reduce
   llamadas y cierra el ciclo con el ciudadano. Requiere configurar SMTP.

2. **Adjuntar documentos**
   Permitir fotos o PDF en la solicitud (con límite de tamaño y validación de tipo).
   Útil para casos de medicamentos, recetas o documentación de respaldo.

3. **Reportes por período**
   Filtro mensual/trimestral en el dashboard y exportación con esos rangos.
   Convierte los indicadores en insumo para reuniones de gestión.

4. **Migración a PostgreSQL**
   Cuando haya más de ~20 usuarios concurrentes o necesidad de respaldo en caliente.
   El cambio es de configuración, no de código.

## Prioridad media

5. **Autenticación de dos factores (2FA)** para administradores y jefaturas.
6. **Bitácora de cambios (auditoría)**: quién cambió el estado de una OIRS y cuándo.
7. **Respuestas prediseñadas** por tipo de solicitud, para agilizar casos frecuentes.
8. **Recordatorio de plazo**: alerta al funcionario a 3 días del vencimiento.
9. **Encuesta post-respuesta**: enviar la encuesta automáticamente al resolver el caso.
10. **Panel público de transparencia**: cantidad de casos y tiempos promedio, sin datos personales.

## Prioridad baja (experiencia y alcance)

11. **PWA instalable** con acceso directo desde el teléfono.
12. **Multi-idioma** español/mapudungun para pertinencia cultural.
13. **Modo kiosco** para autoatención en el hall del CESFAM.
14. **Integración con Rayen/Some**: evitar doble registro de datos.
15. **Firma digital simple** de la respuesta oficial.

## Mejoras de calidad técnica

16. **Pruebas unitarias con pytest-django** y cobertura mínima de 80% en formularios y permisos.
17. **Auditoría WCAG con axe DevTools** y prueba con lector de pantalla.
18. **CI/CD** (GitHub Actions) con `check`, migraciones y pruebas antes de desplegar.
19. **Monitoreo externo** del endpoint `/api/health/` con alerta a correo.
20. **Política de retención de datos** y purga automática de encuestas antiguas.

## Cómo priorizar

| Criterio | Peso |
|---|---|
| Impacto en el ciudadano | 40% |
| Riesgo operativo que reduce | 30% |
| Esfuerzo de implementación | 20% |
| Disponibilidad de tiempo del equipo | 10% |

Con ese criterio, el orden sugerido para el próximo semestre es:
**correo → adjuntos → reportes por período → 2FA → auditoría**.
