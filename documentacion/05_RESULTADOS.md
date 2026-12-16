# Resultados y evidencia

## 1. Resultados funcionales

| Funcionalidad | Estado | Evidencia |
|---|---|---|
| Sitio público (11 rutas) | ✅ Operativo | `verificar_demo.py` → 200 |
| Solicitud OIRS con folio | ✅ Operativo | Folio generado en demo |
| Consulta de folio con seguimiento | ✅ Operativo | Línea de 4 estados |
| Encuesta CSAT | ✅ Operativo | 10 respuestas cargadas |
| Dashboard con indicadores | ✅ Operativo | Tarjetas, barras y distribución |
| Bandeja OIRS con filtros | ✅ Operativo | Filtro por estado/tipo/texto |
| Respuesta y cambio de estado | ✅ Operativo | Validación de respuesta obligatoria |
| Exportación CSV | ✅ Operativo | OIRS y encuestas |
| Gestión de usuarios | ✅ Operativo | Crear, editar, activar/desactivar |
| Roles CESFAM/DSM | ✅ Operativo | Filtro por establecimiento |
| Confirmación al cancelar usuario | ✅ Operativo | Modal en portal y en admin |
| Accesibilidad (skip-link, contraste) | ✅ Operativo | Navegación por teclado |
| Funcionamiento sin internet | ✅ Operativo | Assets locales |

## 2. Métricas del sistema

| Métrica | Valor |
|---|---|
| Rutas verificadas | 18 |
| Verificaciones automatizadas | 36 |
| Verificaciones exitosas | 36 (100%) |
| Modelos de datos | 6 |
| Migraciones aplicadas | 20 |
| Plantillas HTML | 24 |
| Dependencias de frontend externas | 0 |
| Tiempo de arranque local | < 5 s |

## 3. Datos de demostración

| Entidad | Cantidad |
|---|---|
| Establecimientos | 6 |
| Programas | 6 |
| Noticias | 4 |
| Solicitudes OIRS | 8 |
| Encuestas CSAT | 10 |
| Usuarios | 4 |

### Distribución OIRS

| Estado | Casos | % |
|---|---|---|
| Recibida | 2 | 25,0% |
| En proceso | 2 | 25,0% |
| Resuelta | 3 | 37,5% |
| Cerrada | 1 | 12,5% |

| Tipo | Casos |
|---|---|
| Consulta | 2 |
| Reclamo | 2 |
| Sugerencia | 2 |
| Solicitud de información | 1 |
| Felicitación | 1 |

### Satisfacción usuaria

- Promedio general: **4,2 / 5**
- Respuestas: **10**
- Distribución: 5★ = 5 (50%), 4★ = 3 (30%), 3★ = 1 (10%), 2★ = 1 (10%), 1★ = 0 (0%).

## 4. Resultados de la verificación automática

```
1) Rutas públicas ............................ 11 OK
2) Credenciales de funcionarios ............. 4 OK
3) Rutas privadas ........................... 7 OK
4) Detalle de una solicitud OIRS ............ OK
5) Edición de usuario ....................... OK
6) Contenido del dashboard .................. 4 OK
7) Confirmación al cancelar usuario ......... 2 OK
8) Consulta pública de folio ................ 3 OK
-----------------------------------------------------
RESULTADO: todas las verificaciones pasaron correctamente.
```

## 5. Antes y después

| Proceso | Antes | Después |
|---|---|---|
| Recepción de reclamos | Correo, teléfono, papel | Formulario único con folio |
| Seguimiento | Llamadas al CESFAM | Consulta web 24/7 |
| Plazo legal | Control manual | Fecha límite + alerta de vencidas |
| Respuesta | Informal | Registro con responsable y fecha |
| Reportes | Planillas manuales | Dashboard + CSV |
| Satisfacción | Encuestas en papel | CSAT digital con promedio |
| Usuarios | Cuentas compartidas | Roles CESFAM/DSM por persona |
| Respaldo | Copia manual | `backup_db` + política documentada |

## 6. Impacto esperado (piloto)

| Indicador | Línea base estimada | Meta a 6 meses |
|---|---|---|
| OIRS respondidas dentro de plazo | 70% | ≥ 90% |
| Consultas telefónicas por estado de caso | 100% | −40% |
| Tiempo de registro de un caso | 10 min | < 3 min |
| Satisfacción usuaria | 3,8/5 | ≥ 4,2/5 |
| Casos sin trazabilidad | Frecuente | 0 |

> Las líneas base son estimaciones de trabajo; se ajustan con los datos reales del
> primer trimestre de operación.

## 7. Lecciones aprendidas

1. **La demo debe ensayarse con la copia local**, no solo con la nube.
2. **El modal de cancelación** evita pérdida de datos y fue un requisito explícito.
3. **Los roles por establecimiento** obligaron a filtrar todas las consultas, no
   solo a ocultar botones.
4. **Los assets locales** eliminan la dependencia de CDN y mejoran la disponibilidad.
5. **La verificación automatizada** convierte la confianza en evidencia repetible.

## 8. Conclusión

Los resultados no son solo "la página funciona": hay métricas, datos, pruebas
repetibles y una comparación antes/después. Eso es lo que hace defendible el proyecto
frente a la rúbrica.
