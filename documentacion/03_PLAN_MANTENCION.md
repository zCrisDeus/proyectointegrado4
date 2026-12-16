# Plan de mantención y continuidad operativa

**Sistema:** Portal DSM Padre Las Casas
**Versión:** 1.0
**Vigencia:** 12 meses, con revisión semestral
**Responsable general:** Encargado/a de Informática del Departamento de Salud Municipal

## 1. Objetivo

Asegurar que el portal permanezca disponible, seguro y actualizado durante su ciclo
de vida, con procedimientos claros, responsables definidos y evidencia de cada
intervención. El plan cubre mantención **correctiva, preventiva y evolutiva**, más
un plan de **continuidad** para la demostración y para la operación real.

## 2. Alcance

| Incluye | No incluye (responsable externo) |
|---|---|
| Aplicación Django, plantillas, assets locales | Red, firewall municipal y enlaces WAN |
| Base de datos SQLite y respaldos | Infraestructura AWS (compañero de equipo / TI) |
| Configuración y variables de entorno | Soporte de escritorio y hardware |
| Monitoreo de salud y registros | Licencias de software de terceros |
| Actualización de contenidos (noticias, programas) | Telefonía y Call Center |

## 3. Roles y responsabilidades (RACI)

| Actividad | Jefe/a DSM | Encargado/a OIRS | Desarrollador | Informática municipal |
|---|---|---|---|---|
| Priorizar requerimientos | **A** | C | R | I |
| Corregir errores | I | C | **R/A** | I |
| Gestionar contenidos | I | **R/A** | C | I |
| Respaldos y restauración | I | C | R | **A** |
| Seguridad y accesos | A | I | R | **R** |
| Despliegue AWS | I | I | R | **A** |
| Aprobación de cambios | **A** | C | R | I |

**R** = responsable de ejecutar · **A** = aprueba/rinde cuentas · **C** = consultado · **I** = informado.

## 4. Inventario de componentes

| Componente | Ubicación | Criticidad | Respaldo |
|---|---|---|---|
| Código fuente | Carpeta del proyecto / repositorio Git | Alta | Copia en Git + ZIP fechado |
| Base de datos | `db.sqlite3` | Crítica | Diario + semanal externo |
| Assets locales | `static/vendor/` | Media | Incluidos en el ZIP |
| Configuración | Variables de entorno / `settings.py` | Alta | Documentada en este plan |
| Documentación | `documentacion/` | Media | Copia en la nube institucional |

## 5. Mantención preventiva

### 5.1 Calendario

| Frecuencia | Tarea | Responsable | Evidencia |
|---|---|---|---|
| **Diaria** | Verificar `/health` y `/api/health/` | Encargado TI | Captura o registro |
| **Diaria** | Respaldo de base de datos | Automático / TI | Archivo con fecha |
| **Semanal** | Copiar respaldo a unidad externa o nube | TI | Registro de copia |
| **Semanal** | Revisar solicitudes OIRS vencidas | Encargado OIRS | Reporte de bandeja |
| **Mensual** | Actualizar Django y dependencias de seguridad | Desarrollador | `pip list`, changelog |
| **Mensual** | Revisar logs y errores 500 | Desarrollador | Registro de incidentes |
| **Mensual** | Verificar usuarios activos y roles | Superusuario | Listado de usuarios |
| **Trimestral** | Prueba de restauración de respaldo | TI + Desarrollador | Acta de restauración |
| **Trimestral** | Revisión de accesibilidad y contraste | Desarrollador | Checklist WCAG |
| **Semestral** | Revisión del plan y matriz de riesgos | Jefe DSM | Versión firmada |
| **Anual** | Rotación de credenciales y revisión de permisos | TI | Registro de cambios |

### 5.2 Actualización de dependencias

```bash
pip list --outdated
pip install --upgrade Django
pip check
python manage.py check
python verificar_demo.py
```

Regla: actualizar primero en una copia de pruebas, nunca directamente en la versión
usada para la demo. Django publica parches de seguridad; aplicar dentro de 7 días
si el parche es de severidad alta.

## 6. Mantención correctiva

### 6.1 Niveles de incidente y tiempos de respuesta

| Nivel | Ejemplo | Respuesta | Restauración objetivo |
|---|---|---|---|
| **P1 – Crítico** | Portal caído o base corrupta | 15 min | 2 horas |
| **P2 – Alto** | No se pueden registrar solicitudes | 30 min | 4 horas |
| **P3 – Medio** | Error en un filtro o reporte | 1 día hábil | 3 días hábiles |
| **P4 – Bajo** | Texto, estilo o mejora menor | 3 días hábiles | Próxima versión |

### 6.2 Procedimiento de incidente

1. **Detectar:** monitoreo de `/health`, aviso de usuario o revisión de logs.
2. **Registrar:** fecha, hora, síntoma, usuarios afectados, captura.
3. **Contener:** si es grave, activar la copia local de respaldo (`iniciar.bat`).
4. **Diagnosticar:** revisar `logs/`, `python manage.py check`, reproducir el error.
5. **Corregir:** aplicar cambio mínimo, probar en copia, luego en producción.
6. **Verificar:** ejecutar `verificar_demo.py` y validar con el usuario.
7. **Cerrar:** documentar causa raíz y acción preventiva.

### 6.3 Matriz de riesgos

| Riesgo | Prob. | Impacto | Mitigación |
|---|---|---|---|
| Caída de AWS durante la demo | Media | Alto | Copia local con `iniciar.bat` y datos ya cargados |
| Pérdida de la base de datos | Baja | Crítico | Respaldo diario + copia semanal externa |
| Error tras actualización | Media | Alto | Pruebas en copia y rollback con ZIP anterior |
| Acceso indebido al panel | Baja | Alto | Roles, contraseñas robustas, rotación y revisión mensual |
| Crecimiento de datos | Baja | Medio | Migración planificada a PostgreSQL |
| Dependencia de internet | Media | Medio | Assets locales; el portal funciona en LAN sin internet |

## 7. Mantención evolutiva (hoja de ruta)

| Prioridad | Mejora | Esfuerzo | Beneficio |
|---|---|---|---|
| Alta | Notificación por correo del folio y respuesta | 2 días | Reduce consultas telefónicas |
| Alta | Migración a PostgreSQL | 2 días | Concurrencia y respaldo en caliente |
| Media | Panel de reportes por período (mensual/trimestral) | 3 días | Indicadores para gestión |
| Media | Adjuntar documentos a la solicitud | 2 días | Evidencia para casos complejos |
| Media | 2FA para administradores | 1 día | Seguridad reforzada |
| Baja | Aplicación móvil/PWA instalable | 4 días | Acceso desde teléfono |
| Baja | Multi-idioma español/mapudungun | 5 días | Pertinencia cultural |

Priorización: impacto en el usuario, riesgo operativo y esfuerzo. Cada mejora pasa
por el flujo de cambios de la sección 9.

## 8. Respaldos y restauración

### 8.1 Política

- **Frecuencia:** diaria automática (o al cierre del día) + semanal externa.
- **Retención:** 7 diarios, 4 semanales, 12 mensuales.
- **Cifrado:** el respaldo externo debe viajar cifrado (ZIP con contraseña o nube institucional).
- **Ubicación:** dos medios distintos (equipo servidor + nube/unidad externa).
- **Prueba:** restauración trimestral en un equipo de prueba.

### 8.2 Respaldo con el servidor encendido

```bash
python manage.py backup_db
```

Genera `db_portable.sqlite3` de forma segura. Copiarlo y renombrarlo a `db.sqlite3`.

### 8.3 Restauración

1. Detener el servidor (Ctrl+C).
2. Renombrar la base actual: `db.sqlite3` → `db.sqlite3.bak`.
3. Copiar el respaldo como `db.sqlite3`.
4. Ejecutar `python manage.py migrate` (por si hay cambios de esquema).
5. Iniciar con `iniciar.bat` y ejecutar `verificar_demo.py`.
6. Confirmar datos con el encargado OIRS.

**Criterio de éxito:** el portal responde, las credenciales funcionan y los registros
del último respaldo están disponibles.

## 9. Gestión de cambios

1. Crear rama `mejora/<descripcion>`.
2. Desarrollar y probar en copia local.
3. Ejecutar `python manage.py check`, `python manage.py makemigrations --check` y
   `python verificar_demo.py`.
4. Revisión por pares (compañero o encargado TI).
5. Desplegar en ventana de baja demanda (fuera de 08:00–12:00).
6. Verificar `/health` y rutas críticas.
7. Registrar versión, fecha, responsable y cambios.
8. Rollback: restaurar ZIP anterior + respaldo de base.

## 10. Monitoreo y observabilidad

| Señal | Fuente | Umbral de alerta |
|---|---|---|
| Disponibilidad | `/health` cada 5 min | 2 fallos consecutivos |
| Errores 5xx | Log de Gunicorn/Django | > 5 en 10 min |
| Latencia | Log de acceso | > 2 s promedio |
| Vencimiento OIRS | Dashboard | > 5 casos vencidos |
| Disco | Servidor | < 15% libre |
| Respaldo | Carpeta de respaldos | Sin archivo del día |

El endpoint `/api/health/` devuelve JSON con estado, base de datos y versión, y es
apto para un chequeo externo (UptimeRobot, CloudWatch, etc.).

## 11. Seguridad operativa

- Cambiar las credenciales de demostración al iniciar operación real.
- Una cuenta por funcionario; prohibido compartir claves.
- Desactivar de inmediato la cuenta de quien deja el servicio.
- Revisar permisos de superusuario cada mes.
- Mantener `DEBUG=0` y `DJANGO_SECRET_KEY` fuera del código en producción.
- Usar HTTPS; el proyecto ya define `SECURE_PROXY_SSL_HEADER` y cookies seguras.
- No cargar datos reales de pacientes en la demo.
- Aplicar principio de mínima exposición: solo los datos necesarios para la OIRS.

## 12. Continuidad para la presentación

| Escenario | Acción |
|---|---|
| AWS responde | Abrir la URL de AWS y usar los datos cargados |
| AWS falla | Abrir `iniciar.bat` en el notebook y usar `http://localhost:8000` |
| No hay internet | La copia local funciona igual (assets locales) |
| Falla la base | Restaurar `db_portable.sqlite3` y reiniciar |
| Falla un formulario | Continuar la demo con la bandeja OIRS y el dashboard |

**Regla de oro:** la demo nunca depende de un solo entorno. La copia local es el
respaldo oficial y debe probarse el mismo día de la presentación.

## 13. Presupuesto estimado (referencial)

| Ítem | Horas/mes | Costo relativo |
|---|---|---|
| Monitoreo y respaldos | 4 | Bajo |
| Actualizaciones y parches | 3 | Bajo |
| Soporte a usuarios OIRS | 6 | Medio |
| Mejoras evolutivas | 8 | Medio |
| Infraestructura AWS (piloto) | — | Bajo/medio según tráfico |

## 14. Indicadores del plan (KPI)

| KPI | Meta |
|---|---|
| Disponibilidad mensual | ≥ 99% |
| Restauraciones exitosas | 100% de las pruebas |
| Incidentes P1 resueltos en < 2 h | ≥ 95% |
| Respaldos diarios completados | 100% |
| OIRS respondidas dentro de plazo | ≥ 90% |
| Satisfacción usuaria | ≥ 4,0/5 |

## 15. Aprobación

| Rol | Nombre | Firma | Fecha |
|---|---|---|---|
| Jefe/a DSM | | | |
| Encargado/a OIRS | | | |
| Informática municipal | | | |
| Desarrollador | | | |

*Documento versionado. Cada cambio se registra con fecha y responsable.*
