# Exposición oral (10 minutos)

**Objetivo:** comunicar problema, solución, evidencia y aprendizaje con claridad,
sin leer diapositivas.

## Estructura y tiempos

| Min | Bloque | Idea fuerza |
|---|---|---|
| 0:00–1:00 | Apertura | "Un vecino puede perder su reclamo; hoy eso cambia." |
| 1:00–2:30 | Problema | Dispersión, sin folio, sin plazo, sin datos |
| 2:30–4:00 | Solución | Portal ciudadano + panel interno |
| 4:00–5:30 | Arquitectura | Django, SQLite, sin CDN, portable |
| 5:30–7:30 | Demo | Flujo completo en vivo |
| 7:30–8:30 | Resultados | 36/36, 4,2/5, trazabilidad |
| 8:30–9:30 | Estándares y mantención | Accesibilidad, seguridad, respaldos |
| 9:30–10:00 | Cierre | Impacto y siguiente paso |

## Apertura (memorizar)

> "En Padre Las Casas, un reclamo por demora en la entrega de medicamentos puede
> terminar en una llamada sin respuesta. No porque no importe, sino porque no hay
> un sistema que lo sostenga. Hoy presentamos el portal que le da folio, plazo y
> seguimiento a cada caso."

## Problema (3 ideas, no más)

1. La información está repartida en teléfono, papel y correo.
2. El ciudadano no sabe en qué va su caso.
3. El equipo no tiene indicadores para mejorar.

## Solución (mostrar, no enumerar)

- "El ciudadano ve esto" → portal público.
- "El funcionario ve esto" → dashboard y bandeja.
- "El jefe ve esto" → indicadores y exportación.

Frase clave: **"El mismo caso, visto desde los dos lados."**

## Arquitectura (sin tecnicismos excesivos)

- Django 5.2: framework estándar, seguro y mantenible.
- SQLite: suficiente para el piloto, portable, sin instalar servidor.
- Bootstrap e iconos locales: funciona sin internet.
- Variables de entorno: mismo código en local y en AWS.

Si preguntan por escalabilidad: "migrar a PostgreSQL es cambiar la configuración de
`DATABASES`, no reescribir la aplicación".

## Demo (ensayada)

Seguir `04_GUION_DEMO.md`. Reglas:

- Hablar mientras se navega; no pelear con el mouse.
- Si algo falla, usar el plan B sin disculparse en exceso.
- Cerrar la demo con la consulta de folio mostrando la respuesta: es el momento
  más contundente.

## Resultados (números concretos)

- 36 verificaciones automáticas, 36 correctas.
- 8 solicitudes y 10 encuestas de ejemplo.
- Satisfacción 4,2/5.
- 4 credenciales y 3 roles funcionando.
- 0 dependencias externas de frontend.

Frase clave: **"No es que 'funciona': puedo demostrarlo ahora."**

## Estándares y mantención (30 segundos)

- Accesibilidad: skip-link, alto contraste, teclado, Ley 20.422.
- Datos: Ley 19.628/21.719, minimización.
- OIRS: Ley 20.584, plazo de 15 días hábiles.
- Mantención: respaldo diario, restauración trimestral, actualizaciones mensuales,
  copia local de continuidad.

## Cierre (memorizar)

> "Este portal no reemplaza a las personas: les da tiempo. Tiempo para responder a
> tiempo, para medir y para mejorar. Gracias."

## Consejos de oratoria

- Ensayar en voz alta al menos 3 veces, una con cronómetro.
- No leer la presentación; usar palabras clave.
- Mirar al jurado en las pausas.
- Modular: bajar la velocidad en los números.
- Si se olvida una parte, saltar a la demo: siempre recupera la atención.
- Tener el guion impreso como red de seguridad.
