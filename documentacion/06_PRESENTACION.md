# Presentación (12 diapositivas)

**Duración:** 10 minutos de exposición + 5 de demo + preguntas
**Formato sugerido:** 16:9, tipografía Inter, paleta azul institucional.

---

## Diapositiva 1 — Portada

**Título:** Portal de Salud Municipal
**Subtítulo:** DSM Padre Las Casas — atención cercana, trazable y medible
**Elementos:** logo o marca DSM, nombres del equipo, asignatura, fecha.

**Guion:** "Presentamos el Portal de Salud Municipal de Padre Las Casas: un canal
digital para informar, recibir solicitudes OIRS y medir la calidad de la atención."

---

## Diapositiva 2 — El problema

**Contenido:**
- Información dispersa entre teléfono, papel y correo.
- Sin folio ni trazabilidad de reclamos.
- Plazos legales sin control.
- Sin indicadores para gestionar.
- Adultos mayores con dificultad de acceso.

**Guion:** "Hoy un reclamo puede perderse. No hay folio, no hay plazo visible y no
hay datos para mejorar."

---

## Diapositiva 3 — La solución

**Contenido (dos columnas):**
- **Portal ciudadano:** establecimientos, programas, noticias, OIRS, consulta de folio, encuesta.
- **Panel interno:** dashboard, bandeja OIRS, respuestas, exportación, usuarios y roles.

**Guion:** "Una sola plataforma, dos experiencias: lo que ve el vecino y lo que ve
el funcionario."

---

## Diapositiva 4 — Arquitectura

**Diagrama:**

```
Navegador → Django 5.2 → SQLite
             ├── portal público
             └── panel interno
```

**Bulos:** MVC/MVT, Bootstrap local, sin CDN, desplegable en Docker/AWS.

**Guion:** "Tecnología estándar, portable y sin dependencias externas para el frontend."

---

## Diapositiva 5 — Flujo del ciudadano

**Pasos con iconos:**
1. Ingresa al portal.
2. Encuentra su CESFAM.
3. Envía solicitud OIRS.
4. Recibe folio y plazo.
5. Consulta el estado en línea.
6. Evalúa la atención.

**Guion:** "El ciudadano no necesita crear cuenta: recibe un folio y sigue su caso."

---

## Diapositiva 6 — Flujo del funcionario

**Pasos:**
1. Inicia sesión.
2. Ve solo su establecimiento (rol CESFAM) o toda la red (DSM).
3. Filtra y prioriza.
4. Responde y cambia estado.
5. El sistema sella la fecha.
6. Exporta a Excel.

**Guion:** "El funcionario trabaja con lo que le corresponde y deja evidencia."

---

## Diapositiva 7 — Demo en vivo

**Contenido:** captura del dashboard + los 5 pasos de la demo.

**Guion:** "Ahora mostramos el flujo completo: solicitud, seguimiento, respuesta y
medición. Si la nube falla, seguimos con la copia local."

*Aquí se ejecuta el guion de `04_GUION_DEMO.md`.*

---

## Diapositiva 8 — Resultados

**Tabla:**
- 36/36 verificaciones OK.
- 8 OIRS y 10 encuestas de ejemplo.
- Satisfacción promedio 4,2/5.
- 4 roles/credenciales operativas.
- 0 dependencias externas de frontend.

**Guion:** "No mostramos solo pantallas: mostramos evidencia repetible."

---

## Diapositiva 9 — Estándares y accesibilidad

**Contenido:**
- WCAG 2.1 AA (objetivo), Ley 20.422.
- Ley 20.584 (plazo OIRS), Ley 19.628/21.719 (datos).
- Skip-link, alto contraste, foco visible, tamaño de texto.
- Seguridad: CSRF, roles, contraseñas validadas, HTTPS en producción.

**Guion:** "La accesibilidad y la protección de datos no son extras: son requisitos."

---

## Diapositiva 10 — Plan de mantención

**Contenido:**
- Respaldos diarios/semanales + restauración trimestral.
- Actualizaciones mensuales de seguridad.
- Incidentes P1–P4 con tiempos objetivo.
- Roles RACI y gestión de cambios.
- Copia local como continuidad.

**Guion:** "El sistema no termina cuando se entrega: tiene un plan de vida."

---

## Diapositiva 11 — Riesgos y mejoras

**Contenido:**
- Riesgo: caída de AWS → mitigación local.
- Riesgo: SQLite → PostgreSQL al escalar.
- Mejoras: notificaciones, adjuntos, 2FA, reportes por período.

**Guion:** "Sabemos qué puede fallar y qué haremos después."

---

## Diapositiva 12 — Cierre

**Mensaje:** "Un portal que informa, escucha y mide."
**Llamado:** "Gracias. Quedamos atentos a sus preguntas."

**Elementos:** URL de demo, credenciales de prueba (solo demo), QR opcional.

---

## Consejos de diseño

- Máximo 6 líneas por diapositiva, 28–32 pt.
- Una idea por slide; el detalle va en la voz.
- Usar capturas reales del portal (inicio, dashboard, modal de cancelación).
- Evitar animaciones distractoras; transiciones suaves.
- Numerar las diapositivas y ensayar con cronómetro.
