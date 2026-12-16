# Defensa: preguntas probables y respuestas

## Sobre el problema y la solución

**1. ¿Por qué este proyecto y no una página en redes sociales?**
Porque una publicación no genera folio, no controla plazos ni deja evidencia. El
portal convierte un trámite informal en un proceso trazable.

**2. ¿Qué problema concreto resuelve?**
La pérdida de solicitudes y la falta de seguimiento. Cada caso nace con folio, plazo
y estado, y el ciudadano puede consultarlo sin llamar.

**3. ¿Quién lo usa?**
Tres perfiles: ciudadano (sin cuenta), funcionario CESFAM (solo su establecimiento)
y administrador/DSM (toda la red).

## Sobre la tecnología

**4. ¿Por qué Django y no PHP, Node o WordPress?**
Django trae autenticación, ORM, CSRF, migraciones y admin maduros. WordPress está
orientado a contenido, no a flujos con roles y plazos. Django reduce código inseguro
y facilita la mantención.

**5. ¿Por qué SQLite? ¿Aguanta?**
Para un piloto municipal con decenas de usuarios concurrentes, sí. SQLite evita
instalar y administrar un servidor de base de datos y facilita la portabilidad. Si
el volumen crece, se migra a PostgreSQL cambiando `DATABASES`; el ORM no cambia.

**6. ¿Qué pasa si se cae AWS?**
Existe una copia local idéntica que se levanta con `iniciar.bat` y funciona sin
internet, porque Bootstrap, iconos y fuente están dentro del proyecto. Es parte del
diseño de continuidad, no un parche de último minuto.

**7. ¿Cómo se protege la información?**
Roles y permisos en servidor, filtrado por establecimiento, CSRF, contraseñas
validadas, HTTPS en producción, `DEBUG=0`, secretos por variables de entorno y
respaldo cifrado. Además, la demo no usa datos reales de pacientes.

**8. ¿Cumple la Ley 19.628 / 21.719?**
El diseño aplica minimización (solo datos necesarios), finalidad declarada, acceso
restringido y posibilidad de eliminar registros. Para producción se debe agregar
política de privacidad, consentimiento explícito y plazo de retención.

**9. ¿Y el plazo de 15 días hábiles?**
Está en el modelo: `fecha_limite` se calcula al crear la solicitud y el dashboard
alerta los casos vencidos. Se alinea con la Ley 20.584.

## Sobre la demo y la calidad

**10. ¿Qué pasa si falla la demo?**
Hay un plan B documentado: copia local, datos ya cargados y un guion con pasos
alternativos. La demo se ensaya el mismo día en el equipo que se usará.

**11. ¿Cómo sé que funciona?**
`verificar_demo.py` recorre rutas públicas y privadas, las 4 credenciales, el detalle
OIRS, el seguimiento de folio y el modal del admin. Hoy: 36/36.

**12. ¿Tiene pruebas unitarias?**
La verificación actual es una prueba de humo automatizada. La siguiente etapa es
migrarla a `pytest-django` con cobertura de formularios y permisos.

**13. ¿Es accesible?**
Incluye skip-link, foco visible, alto contraste, modo oscuro, tamaño de texto,
etiquetas y mensajes de error. Falta una auditoría formal con axe y lector de pantalla.

**14. ¿Por qué el modal de cancelar?**
Porque al crear un usuario se pierden datos si se cancela por error. El modal pide
confirmación explícita con "No, continuar" y "Sí, cancelar", tanto en el portal como
en el admin.

## Sobre gestión y proyección

**15. ¿Cómo se mantiene en el tiempo?**
Con el plan de mantención: respaldo diario, copia semanal externa, restauración
trimestral, actualizaciones mensuales, niveles de incidente y gestión de cambios.

**16. ¿Cuál es el mayor riesgo?**
La dependencia de una sola persona que sepa operarlo. Se mitiga con documentación,
roles definidos y transferencia de conocimiento.

**17. ¿Qué harían con más tiempo?**
Notificaciones por correo, adjuntos, reportes por período, 2FA y migración a
PostgreSQL. Están priorizados por impacto y esfuerzo.

**18. ¿Cómo se mide el éxito?**
OIRS respondidas dentro de plazo (meta ≥ 90%), reducción de llamadas por estado,
satisfacción ≥ 4,2/5 y cero casos sin trazabilidad.

**19. ¿Por qué dos roles y no permisos granulares?**
Porque el modelo actual refleja la operación real: CESFAM ve su establecimiento y
DSM ve la red. Los permisos granulares se agregan cuando exista una necesidad
concreta, no antes.

**20. ¿Qué defenderían como lo más valioso?**
La trazabilidad: un folio, un plazo, un responsable y una respuesta. Todo lo demás
—dashboard, encuestas, exportación— existe para sostener eso.

## Técnica para responder

1. Repetir la pregunta en una frase (gana tiempo y confirma comprensión).
2. Responder en 20–30 segundos.
3. Si no se sabe: "No lo hemos medido; lo abordaríamos así…".
4. Cerrar con una consecuencia práctica.

## Errores que evitar

- Decir "es que no me dio tiempo".
- Prometer funciones que no existen.
- Discutir con el jurado.
- Mentir sobre métricas o pruebas.
- Leer la respuesta de una diapositiva.
