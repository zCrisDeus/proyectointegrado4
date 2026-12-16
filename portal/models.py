from datetime import timedelta

from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
import uuid


def _sumar_dias_habiles(fecha, dias):
    """Suma días hábiles (lunes a viernes) a una fecha."""
    actual = fecha
    sumados = 0
    while sumados < dias:
        actual += timedelta(days=1)
        if actual.weekday() < 5:
            sumados += 1
    return actual


class Establecimiento(models.Model):
    """Establecimientos de salud de la red DSM Padre Las Casas."""
    TIPOS = [
        ('CESFAM', 'CESFAM'),
        ('CECOSF', 'CECOSF'),
        ('POSTA', 'Posta Rural'),
        ('SAR', 'SAR'),
        ('CGR', 'CGR'),
    ]
    nombre = models.CharField(max_length=200)
    tipo = models.CharField(max_length=10, choices=TIPOS)
    direccion = models.CharField(max_length=300)
    telefono = models.CharField(max_length=50, blank=True)
    email = models.EmailField(blank=True)
    horario_lunes_viernes = models.CharField(max_length=100, default='08:00 - 17:00')
    horario_sabado = models.CharField(max_length=100, default='Cerrado', blank=True)
    horario_urgencia = models.CharField(max_length=100, blank=True,
                                         help_text='Horario SAR/Urgencia si aplica')
    tiene_sar = models.BooleanField(default=False)
    latitud = models.FloatField(null=True, blank=True)
    longitud = models.FloatField(null=True, blank=True)
    descripcion = models.TextField(blank=True)
    activo = models.BooleanField(default=True)

    class Meta:
        ordering = ['nombre']
        verbose_name_plural = 'Establecimientos'

    def __str__(self):
        return self.nombre


class Programa(models.Model):
    """Programas de salud del DSM."""
    nombre = models.CharField(max_length=200)
    descripcion = models.TextField()
    icono = models.CharField(max_length=50, default='bi-heart-pulse',
                              help_text='Clase de ícono Bootstrap Icons')
    color = models.CharField(max_length=20, default='#2D6A4F')
    publico_objetivo = models.CharField(max_length=200, blank=True)
    activo = models.BooleanField(default=True)

    class Meta:
        ordering = ['nombre']

    def __str__(self):
        return self.nombre


class SolicitudOIRS(models.Model):
    """Solicitudes OIRS (Oficina de Informaciones, Reclamos y Sugerencias)."""
    TIPOS = [
        ('RECLAMO', 'Reclamo'),
        ('SUGERENCIA', 'Sugerencia'),
        ('FELICITACION', 'Felicitación'),
        ('CONSULTA', 'Consulta'),
        ('INFORMACION', 'Solicitud de Información'),
    ]
    ESTADOS = [
        ('RECIBIDA', 'Recibida'),
        ('EN_PROCESO', 'En Proceso'),
        ('RESUELTA', 'Resuelta'),
        ('CERRADA', 'Cerrada'),
    ]
    CANALES = [
        ('WEB', 'Portal Web'),
        ('PRESENCIAL', 'Presencial'),
        ('TELEFONO', 'Teléfono'),
        ('CORREO', 'Correo Electrónico'),
    ]

    folio = models.CharField(max_length=20, unique=True, editable=False)
    tipo = models.CharField(max_length=20, choices=TIPOS)
    estado = models.CharField(max_length=20, choices=ESTADOS, default='RECIBIDA')
    canal = models.CharField(max_length=20, choices=CANALES, default='WEB')

    # Datos del solicitante
    nombre_solicitante = models.CharField(max_length=200)
    rut_solicitante = models.CharField(max_length=15, blank=True)
    email_solicitante = models.EmailField(blank=True)
    telefono_solicitante = models.CharField(max_length=20, blank=True)

    # Contenido
    establecimiento = models.ForeignKey(Establecimiento, on_delete=models.SET_NULL,
                                         null=True, blank=True)
    asunto = models.CharField(max_length=300)
    descripcion = models.TextField()

    # Respuesta
    respuesta = models.TextField(blank=True)
    respondido_por = models.CharField(max_length=200, blank=True)

    # Fechas
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)
    fecha_respuesta = models.DateTimeField(null=True, blank=True)
    fecha_limite = models.DateField(null=True, blank=True,
                                     help_text='15 días hábiles desde la recepción')

    class Meta:
        ordering = ['-fecha_creacion']
        verbose_name = 'Solicitud OIRS'
        verbose_name_plural = 'Solicitudes OIRS'

    def __str__(self):
        return f"{self.folio} - {self.get_tipo_display()}"

    @property
    def esta_vencida(self):
        """True si la solicitud superó el plazo y aún no está resuelta/cerrada."""
        return bool(
            self.fecha_limite
            and self.fecha_limite < timezone.localdate()
            and self.estado not in ('RESUELTA', 'CERRADA')
        )

    def save(self, *args, **kwargs):
        if not self.folio:
            prefix = timezone.now().strftime('%Y%m')
            random_part = uuid.uuid4().hex[:6].upper()
            self.folio = f"OIRS-{prefix}-{random_part}"
        # El plazo legal de 15 días hábiles se calcula solo si no viene definido.
        # Los datos de demostración lo traen explícito y no se sobrescribe.
        if not self.fecha_limite:
            self.fecha_limite = _sumar_dias_habiles(timezone.localdate(), 15)
            update_fields = kwargs.get('update_fields')
            if update_fields is not None:
                kwargs['update_fields'] = set(update_fields) | {'fecha_limite'}
        super().save(*args, **kwargs)


class EncuestaSatisfaccion(models.Model):
    """Encuesta de satisfacción usuario (CSAT)."""
    CALIFICACIONES = [(i, str(i)) for i in range(1, 6)]
    GENEROS = [
        ('M', 'Masculino'),
        ('F', 'Femenino'),
        ('O', 'Otro'),
        ('NR', 'Prefiero no decirlo'),
    ]
    RANGOS_EDAD = [
        ('18-25', '18-25 años'),
        ('26-35', '26-35 años'),
        ('36-45', '36-45 años'),
        ('46-55', '46-55 años'),
        ('56-65', '56-65 años'),
        ('65+', '65 o más años'),
    ]

    folio = models.CharField(max_length=20, unique=True, editable=False)
    establecimiento = models.ForeignKey(Establecimiento, on_delete=models.SET_NULL,
                                         null=True, blank=True)

    # Calificaciones
    trato_personal = models.IntegerField(choices=CALIFICACIONES)
    tiempo_espera = models.IntegerField(choices=CALIFICACIONES)
    informacion_recibida = models.IntegerField(choices=CALIFICACIONES)
    infraestructura = models.IntegerField(choices=CALIFICACIONES)
    satisfaccion_general = models.IntegerField(choices=CALIFICACIONES)

    # Datos demográficos anónimos
    rango_edad = models.CharField(max_length=10, choices=RANGOS_EDAD, blank=True)
    genero = models.CharField(max_length=5, choices=GENEROS, blank=True)
    pueblo_originario = models.BooleanField(default=False,
                                             verbose_name='Pertenece a pueblo originario')
    comentario = models.TextField(blank=True, verbose_name='Comentario adicional')

    fecha_creacion = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-fecha_creacion']
        verbose_name = 'Encuesta de Satisfacción'
        verbose_name_plural = 'Encuestas de Satisfacción'

    def __str__(self):
        return f"{self.folio} - {self.satisfaccion_general}/5"

    def save(self, *args, **kwargs):
        if not self.folio:
            prefix = timezone.now().strftime('%Y%m')
            random_part = uuid.uuid4().hex[:6].upper()
            self.folio = f"CSAT-{prefix}-{random_part}"
        super().save(*args, **kwargs)

    @property
    def promedio(self):
        vals = [self.trato_personal, self.tiempo_espera, self.informacion_recibida,
                self.infraestructura, self.satisfaccion_general]
        return sum(vals) / len(vals)


class Noticia(models.Model):
    """Noticias del DSM."""
    titulo = models.CharField(max_length=300)
    bajada = models.CharField(max_length=500, blank=True)
    contenido = models.TextField()
    imagen_url = models.URLField(blank=True)
    fecha_publicacion = models.DateTimeField(default=timezone.now)
    destacada = models.BooleanField(default=False)
    activa = models.BooleanField(default=True)

    class Meta:
        ordering = ['-fecha_publicacion']

    def __str__(self):
        return self.titulo


class Perfil(models.Model):
    """Perfil funcional: rol CESFAM o DSM, asociado a un usuario del portal."""
    ROLES = [
        ('CESFAM', 'Funcionario CESFAM'),
        ('DSM', 'Funcionario DSM'),
    ]
    usuario = models.OneToOneField(
        User, on_delete=models.CASCADE, related_name='perfil'
    )
    rol = models.CharField(max_length=10, choices=ROLES)
    establecimiento = models.ForeignKey(
        Establecimiento, on_delete=models.SET_NULL, null=True, blank=True
    )
    telefono = models.CharField(max_length=20, blank=True)

    class Meta:
        verbose_name = 'Perfil funcional'
        verbose_name_plural = 'Perfiles funcionales'

    def __str__(self):
        return f'{self.usuario.username} - {self.get_rol_display()}'
