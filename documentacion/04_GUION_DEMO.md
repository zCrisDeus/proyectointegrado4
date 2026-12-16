# Guion de demostración funcional

**Duración total:** 8–10 minutos
**Objetivo:** demostrar el flujo completo ciudadano → funcionario → administrador,
sin depender de AWS.

## Preparación (5 minutos antes)

1. Abrir terminal en la carpeta del proyecto.
2. Ejecutar `python verificar_demo.py` y confirmar el mensaje final:
   `RESULTADO: todas las verificaciones pasaron correctamente.`
3. Ejecutar `iniciar.bat` (o `python manage.py runserver 0.0.0.0:8000`).
4. Abrir dos pestañas:
   - Pestaña A: `http://localhost:8000` (portal ciudadano).
   - Pestaña B: `http://localhost:8000/funcionarios/login/` (panel interno).
5. Tener a mano los folios: `OIRS-202611-A1B2C3`, `OIRS-202611-D4E5F6`.

> Si AWS está disponible, usar esa URL. Si falla, cambiar a localhost sin avisar
> demasiado: "continuamos con el respaldo local, que es idéntico".

## Guion paso a paso

### 1. Inicio (45 s)

- Mostrar el hero y la bajada institucional.
- Señalar los accesos rápidos: "Solicitar OIRS", "Consultar folio", "Encuesta".
- Bajar y mostrar establecimientos, programas y noticias.
- **Mensaje:** "El portal concentra la información que hoy se entrega por teléfono
  o en papel."

### 2. Accesibilidad (30 s)

- Presionar `Tab` desde el inicio: aparece el enlace "Saltar al contenido principal".
- Usar los botones A+ / alto contraste del banner.
- **Mensaje:** "Pensado para personas mayores y con baja visión, conforme a Ley 20.422."

### 3. Solicitud OIRS (90 s)

1. Ir a `/oirs/`.
2. Completar: tipo **Reclamo**, nombre, RUT, email, teléfono, establecimiento.
3. Asunto: "Demora en entrega de medicamentos".
4. Descripción breve.
5. Enviar.
6. **Resultado esperado:** pantalla de éxito con folio nuevo y plazo de 15 días hábiles.
7. Copiar el folio.

**Mensaje:** "Cada caso nace con folio, plazo y trazabilidad. No se pierde en una
bandeja de correo."

### 4. Consulta de folio (45 s)

1. Ir a `/consultar-folio/`.
2. Pegar el folio recién creado.
3. Mostrar estado **Recibida**, plazo y línea de seguimiento.
4. Repetir con `OIRS-202611-A1B2C3` para mostrar una solicitud **Resuelta** con respuesta.

**Mensaje:** "El ciudadano sabe en qué va su caso sin llamar."

### 5. Encuesta CSAT (30 s)

1. Ir a `/encuesta/`.
2. Marcar 5 en trato, 4 en tiempo de espera, 5 en información, 4 en infraestructura,
   5 en satisfacción general.
3. Enviar y mostrar el folio de encuesta.

**Mensaje:** "La calidad se mide, no se supone."

### 6. Dashboard (60 s)

1. Iniciar sesión como `admin` / `AdminDSM2026!`.
2. Mostrar:
   - Tarjetas: total OIRS, pendientes, resueltas, satisfacción promedio.
   - Accesos rápidos.
   - Distribución CSAT con barras.
   - OIRS por estado y por tipo.
   - Alerta de solicitudes vencidas.
3. **Mensaje:** "Estos son los indicadores que hoy no existen para la reunión de equipo."

### 7. Bandeja OIRS (90 s)

1. Ir a **Bandeja OIRS**.
2. Filtrar por estado **Recibida**.
3. Abrir el caso creado en el paso 3.
4. Cambiar estado a **En Proceso**, responder: "Se coordinó con farmacia; entrega
   comprometida para el viernes."
5. Registrar "Respondido por": Encargado OIRS.
6. Guardar y mostrar el mensaje de éxito.
7. Volver a `/consultar-folio/` y mostrar que el ciudadano ya ve la respuesta.
8. **Mensaje:** "El mismo caso, visto desde los dos lados."

### 8. Exportación (20 s)

1. En la bandeja, presionar **Exportar CSV**.
2. Abrir el archivo en Excel: columnas, acentos y fechas correctas.

### 9. Gestión de usuarios y modal de cancelación (60 s)

1. Como `admin`, ir a **Usuarios → Nuevo usuario**.
2. Escribir nombre y usuario.
3. Presionar **Cancelar**.
4. **Resultado esperado:** ventana "¿Seguro que desea cancelar?" con
   "No, continuar" y "Sí, cancelar".
5. Elegir **No, continuar**: los datos siguen ahí.
6. Crear un usuario CESFAM de prueba y mostrar que aparece en el listado.
7. Cerrar sesión e iniciar con el usuario nuevo: solo ve su establecimiento.

**Mensaje:** "Los roles limitan la información a lo que corresponde."

### 10. Cierre (30 s)

- Volver al inicio.
- **Mensaje final:** "Portal ciudadano + gestión interna + medición + respaldo local.
  Todo verificable y disponible hoy."

## Plan B (si algo falla)

| Falla | Acción inmediata |
|---|---|
| AWS no responde | Cambiar a `http://localhost:8000` |
| No hay internet | Continuar: los assets son locales |
| Base dañada | Restaurar `db_portable.sqlite3` y reiniciar |
| Un formulario no valida | Explicar la validación y seguir con la bandeja |
| El proyector no muestra | Narrar con el dashboard y el guion impreso |

## Frases de apoyo

- "El folio es la unidad de trazabilidad."
- "El plazo no es un adorno: el sistema alerta cuando se vence."
- "Los roles no son decorativos: filtran datos por establecimiento."
- "La demo no depende de la nube: la copia local es parte del diseño."
