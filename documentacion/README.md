# Paquete de documentación

Este paquete cubre los ocho criterios de la rúbrica del proyecto final.

## Mapa rúbrica → documento

| Criterio | Puntaje | Documento | Evidencia |
|---|---|---|---|
| 4.1.1.1 Documentación final | 10 | `01_DOCUMENTACION_FINAL.md` + `Informe_Final_DSM.docx` | Arquitectura, módulos, modelo de datos, flujos, instalación |
| 4.1.2.2 Funcionalidad y demo | 20 | `04_GUION_DEMO.md` + `09_MEJORAS_APLICADAS.md` | Demo de 10 pasos, verificación 36/36 |
| 4.1.2.3 Estándares y claridad | 10 | `02_ESTANDARES_CALIDAD.md` | WCAG, leyes, seguridad, mantenibilidad |
| 4.1.4.4 Plan de mantención | 20 | `03_PLAN_MANTENCION.md` | Respaldos, incidentes, RACI, continuidad |
| 4.1.3.5 Presentación | 10 | `06_PRESENTACION.md` | 12 diapositivas con guion |
| 4.1.3.6 Resultados | 10 | `05_RESULTADOS.md` | Métricas, antes/después, impacto |
| 4.1.3.7 Exposición oral | 10 | `07_EXPOSICION_ORAL.md` | Estructura y tiempos de 10 minutos |
| 4.1.3.8 Defensa | 10 | `08_DEFENSA_PREGUNTAS.md` | 20 preguntas con respuestas |

## Archivos

| Archivo | Contenido |
|---|---|
| `00_RESUMEN_EJECUTIVO.md` | Resumen de una página |
| `01_DOCUMENTACION_FINAL.md` | Documento técnico completo |
| `02_ESTANDARES_CALIDAD.md` | Accesibilidad, seguridad y estándares |
| `03_PLAN_MANTENCION.md` | Plan de mantención y continuidad (el de mayor peso) |
| `04_GUION_DEMO.md` | Guion paso a paso de la demo |
| `05_RESULTADOS.md` | Resultados, métricas y evidencia |
| `06_PRESENTACION.md` | Estructura de las 12 diapositivas |
| `07_EXPOSICION_ORAL.md` | Guion de la exposición de 10 minutos |
| `08_DEFENSA_PREGUNTAS.md` | Preguntas probables y respuestas |
| `09_MEJORAS_APLICADAS.md` | Funcionalidades nuevas de esta versión |
| `10_MEJORAS_RECOMENDADAS.md` | Hoja de ruta sugerida |
| `Informe_Final_DSM.docx` | Informe consolidado en Word |
| `generar_informe_docx.py` | Regenera el Word desde los Markdown |

## Cómo regenerar el Word

```bash
pip install python-docx
python documentacion/generar_informe_docx.py
```

## Orden de lectura sugerido

1. `00_RESUMEN_EJECUTIVO.md` (2 minutos).
2. `01_DOCUMENTACION_FINAL.md` (visión técnica).
3. `04_GUION_DEMO.md` (ensayo).
4. `06_PRESENTACION.md` y `07_EXPOSICION_ORAL.md` (ensayo).
5. `08_DEFENSA_PREGUNTAS.md` (repaso).
6. `03_PLAN_MANTENCION.md` (defensa del criterio de mayor peso).

## Antes de entregar

- [ ] Reemplazar nombres del equipo en la portada del Word.
- [ ] Confirmar fecha y asignatura.
- [ ] Cambiar las credenciales de demostración si el docente las solicita.
- [ ] Adjuntar capturas reales (inicio, dashboard, bandeja, modal de cancelación).
- [ ] Ejecutar `python verificar_demo.py` y guardar la salida como evidencia.
- [ ] Probar `iniciar.bat` en el equipo de la presentación.
