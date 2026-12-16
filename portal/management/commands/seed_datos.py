"""Carga inicial de datos realistas para el portal DSM Padre Las Casas.

Uso: python manage.py seed_datos
El comando es idempotente: se puede ejecutar las veces que sea necesario.
"""
from datetime import date, timedelta

from django.contrib.auth.models import Group, User
from django.core.management.base import BaseCommand
from django.utils import timezone

from portal.models import (
    Establecimiento, Programa, SolicitudOIRS,
    EncuestaSatisfaccion, Noticia, Perfil,
)


ESTABLECIMIENTOS = [
    {
        'nombre': 'CESFAM Conunhueno', 'tipo': 'CESFAM',
        'direccion': 'Av. Conunhueno 1234, Padre Las Casas',
        'telefono': '45 2 590 100', 'email': 'conunhueno@dsmplc.cl',
        'horario_lunes_viernes': '08:00 - 17:00',
        'horario_sabado': '09:00 - 13:00', 'horario_urgencia': '24 horas (SAR)',
        'tiene_sar': True, 'latitud': -38.7359, 'longitud': -72.4995,
        'descripcion': 'Atención primaria de salud para las familias del sector Conunhueno, con SAR 24/7.',
    },
    {
        'nombre': 'CESFAM Barroso', 'tipo': 'CESFAM',
        'direccion': 'Av. Barroso 567, Padre Las Casas',
        'telefono': '45 2 590 200', 'email': 'barroso@dsmplc.cl',
        'horario_lunes_viernes': '08:00 - 17:00',
        'horario_sabado': 'Cerrado', 'horario_urgencia': '',
        'tiene_sar': False, 'latitud': -38.7312, 'longitud': -72.4860,
        'descripcion': 'CESFAM Barroso: control prenatal, niñez, adulto mayor y programas de salud familiar.',
    },
    {
        'nombre': 'CECOSF Quepe', 'tipo': 'CECOSF',
        'direccion': 'Sector Quepe, Padre Las Casas',
        'telefono': '45 2 590 310', 'email': 'quepe@dsmplc.cl',
        'horario_lunes_viernes': '08:30 - 16:30',
        'horario_sabado': 'Cerrado', 'horario_urgencia': '',
        'tiene_sar': False, 'latitud': -38.7150, 'longitud': -72.4700,
        'descripcion': 'Centro comunitario de salud familiar del sector Quepe.',
    },
    {
        'nombre': 'Posta Rural Maquehue', 'tipo': 'POSTA',
        'direccion': 'Camino Maquehue km 6, Padre Las Casas',
        'telefono': '45 2 590 420', 'email': 'maquehue@dsmplc.cl',
        'horario_lunes_viernes': '08:30 - 16:00',
        'horario_sabado': 'Cerrado', 'horario_urgencia': '',
        'tiene_sar': False, 'latitud': -38.7680, 'longitud': -72.4400,
        'descripcion': 'Posta rural que atiende a la comunidad de Maquehue y sectores aledaños.',
    },
    {
        'nombre': 'Posta Rural Winkul Mapu', 'tipo': 'POSTA',
        'direccion': 'Sector Winkul Mapu, Padre Las Casas',
        'telefono': '45 2 590 430', 'email': 'winkulmapu@dsmplc.cl',
        'horario_lunes_viernes': '08:30 - 16:00',
        'horario_sabado': 'Cerrado', 'horario_urgencia': '',
        'tiene_sar': False, 'latitud': -38.7500, 'longitud': -72.4200,
        'descripcion': 'Atención de salud primaria con enfoque intercultural en Winkul Mapu.',
    },
    {
        'nombre': 'SAR Padre Las Casas', 'tipo': 'SAR',
        'direccion': 'Av. Padre Las Casas 890, Padre Las Casas',
        'telefono': '45 2 590 500', 'email': 'sar@dsmplc.cl',
        'horario_lunes_viernes': '24 horas',
        'horario_sabado': '24 horas', 'horario_urgencia': 'Atención de urgencia 24/7',
        'tiene_sar': True, 'latitud': -38.7400, 'longitud': -72.5100,
        'descripcion': 'Servicio de Atención de Urgencia (SAR) de la red DSM Padre Las Casas.',
    },
]

PROGRAMAS = [
    ('Programa Salud Familiar', 'Atención integral a las familias del territorio con enfoque biopsicosocial.', 'bi-people-fill', '#2D6A4F', 'Familias de la comuna'),
    ('Programa Niñez y Adolescencia', 'Control de desarrollo, vacunación y promoción de salud en niños y adolescentes.', 'bi-balloon-heart', '#1D3557', 'Niños, niñas y adolescentes'),
    ('Programa Adulto Mayor', 'Evaluación integral, prevención de caídas y acompañamiento a personas mayores.', 'bi-person-heart', '#E76F51', 'Personas de 60 años y más'),
    ('Programa Salud Mental', 'Atención de salud mental en atención primaria y acompañamiento comunitario.', 'bi-brain', '#6A4C93', 'Adolescentes y adultos'),
    ('Programa Enfermedades Crónicas', 'Manejo de diabetes, hipertensión y factores de riesgo cardiovascular.', 'bi-heart-pulse', '#C1121F', 'Personas con enfermedades crónicas'),
    ('Programa Promoción de Salud', 'Talleres, educación sanitaria y participación ciudadana en salud.', 'bi-megaphone', '#0077B6', 'Comunidad en general'),
]

NOTICIAS = [
    {
        'titulo': 'Nuevo horario de atención extendido en CESFAM Conunhueno',
        'bajada': 'Desde este mes el CESFAM Conunhueno amplía su atención los días sábado.',
        'contenido': 'El Departamento de Salud Municipal informa que, a contar de noviembre, el CESFAM Conunhueno ofrecerá atención los días sábado de 09:00 a 13:00 horas para controles de salud, vacunación y consultas de enfermería. Esta medida busca facilitar el acceso de las familias que trabajan durante la semana.',
        'destacada': True, 'dias': 2,
    },
    {
        'titulo': 'Campaña de vacunación contra la influenza 2026',
        'bajada': 'Vacunación gratuita para grupos de riesgo en toda la red DSM.',
        'contenido': 'La red de establecimientos del DSM Padre Las Casas inició la campaña anual de vacunación contra la influenza. Está dirigida a adultos mayores, mujeres embarazadas, niños y niñas, personas con enfermedades crónicas y funcionarios de salud. No se requiere cita previa en los CESFAM.',
        'destacada': False, 'dias': 5,
    },
    {
        'titulo': 'Funcionamiento del SAR 24/7 durante el fin de semana',
        'bajada': 'El Servicio de Atención de Urgencia mantiene atención continua.',
        'contenido': 'El SAR Padre Las Casas mantiene su atención las 24 horas, los 7 días de la semana. Se recuerda a la comunidad que ante una emergencia vital debe llamar al SAMU 131, y que para urgencias menores puede acudir al SAR del DSM.',
        'destacada': False, 'dias': 9,
    },
    {
        'titulo': 'Resultados de la encuesta de satisfacción del primer semestre',
        'bajada': 'La comunidad evaluó con nota 4,2/5 la atención recibida.',
        'contenido': 'Los resultados de la encuesta CSAT aplicada durante el primer semestre muestran una satisfacción general de 4,2 sobre 5. Destacan el trato del personal y la información entregada. El DSM continuará trabajando en la reducción de los tiempos de espera.',
        'destacada': False, 'dias': 14,
    },
]

USUARIOS = [
    {
        'username': 'admin', 'password': 'AdminDSM2026!',
        'first_name': 'María', 'last_name': 'Administradora',
        'email': 'admin@dsmplc.cl', 'rol': 'DSM', 'grupo': 'DSM',
        'establecimiento': None, 'telefono': '45 2 590 000',
        'is_staff': True, 'is_superuser': True,
    },
    {
        'username': 'cesfam.conunhueno', 'password': 'Conunhueno2026!',
        'first_name': 'Carolina', 'last_name': 'Muñoz',
        'email': 'carolina.munoz@conunhueno.cl', 'rol': 'CESFAM', 'grupo': 'CESFAM',
        'establecimiento': 'CESFAM Conunhueno', 'telefono': '45 2 590 101',
        'is_staff': True, 'is_superuser': False,
    },
    {
        'username': 'cesfam.barroso', 'password': 'Barroso2026!',
        'first_name': 'Luis', 'last_name': 'Paredes',
        'email': 'luis.paredes@barroso.cl', 'rol': 'CESFAM', 'grupo': 'CESFAM',
        'establecimiento': 'CESFAM Barroso', 'telefono': '45 2 590 201',
        'is_staff': True, 'is_superuser': False,
    },
    {
        'username': 'dsm.gestion', 'password': 'GestionDSM2026!',
        'first_name': 'Javiera', 'last_name': 'Soto',
        'email': 'javiera.soto@dsmplc.cl', 'rol': 'DSM', 'grupo': 'DSM',
        'establecimiento': None, 'telefono': '45 2 590 110',
        'is_staff': True, 'is_superuser': False,
    },
]

OIRS = [
    {
        'folio': 'OIRS-202611-A1B2C3', 'tipo': 'RECLAMO', 'estado': 'RECIBIDA', 'canal': 'WEB',
        'nombre_solicitante': 'Ana María Rojas', 'rut_solicitante': '12.345.678-9',
        'email_solicitante': 'ana.rojas@correo.cl', 'telefono_solicitante': '+56 9 8123 4567',
        'establecimiento': 'CESFAM Conunhueno',
        'asunto': 'Demora en atención de control prenatal',
        'descripcion': 'Me atendieron hace 50 minutos y aún no me llaman al control prenatal. Solicito información sobre el tiempo de espera estimado.',
        'dias': 1,
    },
    {
        'folio': 'OIRS-202611-D4E5F6', 'tipo': 'SUGERENCIA', 'estado': 'EN_PROCESO', 'canal': 'WEB',
        'nombre_solicitante': 'Ricardo Fuentes', 'rut_solicitante': '13.456.789-0',
        'email_solicitante': 'ricardo.fuentes@correo.cl', 'telefono_solicitante': '+56 9 7234 5678',
        'establecimiento': 'CESFAM Barroso',
        'asunto': 'Ampliar horario de consulta de enfermería',
        'descripcion': 'Sugeriría ampliar el horario de enfermería hasta las 18:00 horas para quienes trabajamos y no podemos asistir antes de las 17:00.',
        'dias': 3,
    },
    {
        'folio': 'OIRS-202611-G7H8I9', 'tipo': 'FELICITACION', 'estado': 'RESUELTA', 'canal': 'PRESENCIAL',
        'nombre_solicitante': 'Eliana Concha', 'rut_solicitante': '15.678.901-2',
        'email_solicitante': 'eliana.concha@correo.cl', 'telefono_solicitante': '',
        'establecimiento': 'CECOSF Quepe',
        'asunto': 'Felicitación al equipo de atención primaria',
        'descripcion': 'Quiero felicitar al equipo del CECOSF Quepe por la amabilidad y claridad en la atención recibida durante la vacunación de mi nieto.',
        'respuesta': 'Gracias por su reconocimiento. Compartiremos sus palabras con el equipo del CECOSF Quepe.',
        'respondido_por': 'Javiera Soto (DSM)', 'dias': 6, 'respuesta_dias': 4,
    },
    {
        'folio': 'OIRS-202611-J1K2L3', 'tipo': 'CONSULTA', 'estado': 'EN_PROCESO', 'canal': 'TELEFONO',
        'nombre_solicitante': 'Patricio Ruiz', 'rut_solicitante': '',
        'email_solicitante': '', 'telefono_solicitante': '+56 45 259 0300',
        'establecimiento': 'Posta Rural Maquehue',
        'asunto': 'Disponibilidad de visitas médicas a domicilio',
        'descripcion': 'Consulto si la Posta Rural Maquehue realiza visitas médicas a domicilio para personas con movilidad reducida.',
        'dias': 8,
    },
    {
        'folio': 'OIRS-202611-M4N5O6', 'tipo': 'INFORMACION', 'estado': 'RESUELTA', 'canal': 'CORREO',
        'nombre_solicitante': 'Sofía Beltrán', 'rut_solicitante': '16.789.012-3',
        'email_solicitante': 'sofia.beltran@correo.cl', 'telefono_solicitante': '+56 9 6456 7890',
        'establecimiento': 'CESFAM Conunhueno',
        'asunto': 'Requisitos para inscripción en CESFAM',
        'descripcion': 'Necesito saber qué documentos debo presentar para inscribir a mi hijo en el CESFAM Conunhueno.',
        'respuesta': 'Debe presentar cédula de identidad del niño/a, certificado de nacimiento y comprobante de domicilio. Puede acudir con cita o durante el horario de atención general.',
        'respondido_por': 'Carolina Muñoz (CESFAM Conunhueno)', 'dias': 11, 'respuesta_dias': 7,
    },
    {
        'folio': 'OIRS-202611-P7Q8R9', 'tipo': 'RECLAMO', 'estado': 'CERRADA', 'canal': 'WEB',
        'nombre_solicitante': 'Miguel Ángel Soto', 'rut_solicitante': '17.890.123-4',
        'email_solicitante': 'miguel.soto@correo.cl', 'telefono_solicitante': '+56 9 5567 8901',
        'establecimiento': 'SAR Padre Las Casas',
        'asunto': 'Falta de información en sala de espera del SAR',
        'descripcion': 'No había pantalla ni avisos sobre el orden de atención en la sala de espera del SAR.',
        'respuesta': 'Se instaló una pantalla informativa y se reforzó la comunicación del orden de atención con el personal del SAR.',
        'respondido_por': 'Javiera Soto (DSM)', 'dias': 18, 'respuesta_dias': 12,
    },
    {
        'folio': 'OIRS-202611-S1T2U3', 'tipo': 'SUGERENCIA', 'estado': 'RECIBIDA', 'canal': 'WEB',
        'nombre_solicitante': 'Daniela Vidal', 'rut_solicitante': '18.901.234-5',
        'email_solicitante': 'daniela.vidal@correo.cl', 'telefono_solicitante': '',
        'establecimiento': 'Posta Rural Winkul Mapu',
        'asunto': 'Más talleres de salud intercultural',
        'descripcion': 'Sería valioso contar con talleres de salud en mapudungun durante el invierno para la comunidad de Winkul Mapu.',
        'dias': 2,
    },
    {
        'folio': 'OIRS-202611-V4W5X6', 'tipo': 'CONSULTA', 'estado': 'RESUELTA', 'canal': 'PRESENCIAL',
        'nombre_solicitante': 'Hugo Henríquez', 'rut_solicitante': '19.012.345-6',
        'email_solicitante': 'hugo.henriquez@correo.cl', 'telefono_solicitante': '+56 9 4789 0123',
        'establecimiento': 'CESFAM Barroso',
        'asunto': 'Horarios de entrega de resultados de exámenes',
        'descripcion': 'Quisiera saber en qué horario se entregan los resultados de laboratorio del CESFAM Barroso.',
        'respuesta': 'Los resultados se entregan de lunes a viernes entre las 10:00 y las 16:00 horas en el mostrador de farmacia del CESFAM Barroso.',
        'respondido_por': 'Luis Paredes (CESFAM Barroso)', 'dias': 13, 'respuesta_dias': 9,
    },
]

ENCUESTAS = [
    ('CSAT-202611-B1B2B3', 'CESFAM Conunhueno', 5, 4, 5, 4, 5, '36-45', 'F', False, 'Muy buena atención, el personal fue amable y explicó todo con claridad.', 1),
    ('CSAT-202611-C2C2C3', 'CESFAM Barroso', 4, 3, 4, 4, 4, '26-35', 'M', False, 'Buena atención, pero la espera fue un poco larga.', 2),
    ('CSAT-202611-D3D3D3', 'CECOSF Quepe', 5, 5, 5, 5, 5, '56-65', 'F', False, 'Excelente servicio, todos muy atentos.', 3),
    ('CSAT-202611-E4E4E4', 'SAR Padre Las Casas', 4, 2, 3, 4, 3, '46-55', 'M', False, 'La urgencia estaba muy concurrida, pero me atendieron bien.', 4),
    ('CSAT-202611-F5F5F5', 'Posta Rural Maquehue', 5, 4, 4, 3, 4, '65+', 'F', True, 'Me atendieron rápido y con mucho respeto.', 6),
    ('CSAT-202611-G6G6G6', 'CESFAM Conunhueno', 3, 3, 4, 5, 4, '18-25', 'NR', False, 'Las instalaciones están muy bien, mejoraría la señalización.', 7),
    ('CSAT-202611-H7H7H7', 'CESFAM Barroso', 4, 4, 5, 4, 5, '36-45', 'F', False, 'La información recibida fue clara y completa.', 9),
    ('CSAT-202611-I8I8I8', 'Posta Rural Winkul Mapu', 5, 5, 4, 4, 5, '26-35', 'O', True, 'Valoré mucho la atención con enfoque intercultural.', 10),
    ('CSAT-202611-J9J9J9', 'SAR Padre Las Casas', 2, 2, 3, 3, 2, '46-55', 'M', False, 'Tiempos de espera largos en horas de mayor demanda.', 12),
    ('CSAT-202611-K0K0K0', 'CESFAM Conunhueno', 5, 5, 5, 5, 5, '56-65', 'F', False, 'Todo excelente, desde la recepción hasta el control médico.', 15),
]


class Command(BaseCommand):
    help = 'Carga datos de prueba realistas del portal DSM Padre Las Casas'

    def handle(self, *args, **options):
        self.stdout.write('Cargando datos de prueba del portal DSM...')

        establecimientos = self._cargar_establecimientos()
        self._cargar_programas()
        self._cargar_noticias()
        self._cargar_usuarios(establecimientos)
        self._cargar_oirs(establecimientos)
        self._cargar_encuestas(establecimientos)

        self.stdout.write(self.style.SUCCESS(
            'Datos listos: {} establecimientos, {} programas, {} noticias, '
            '{} solicitudes OIRS, {} encuestas CSAT y {} usuarios con perfil.'.format(
                Establecimiento.objects.count(), Programa.objects.count(),
                Noticia.objects.count(), SolicitudOIRS.objects.count(),
                EncuestaSatisfaccion.objects.count(), Perfil.objects.count(),
            )
        ))

    def _cargar_establecimientos(self):
        resultado = {}
        for datos in ESTABLECIMIENTOS:
            obj, _ = Establecimiento.objects.update_or_create(
                nombre=datos['nombre'], defaults=datos
            )
            resultado[datos['nombre']] = obj
        return resultado

    def _cargar_programas(self):
        for nombre, descripcion, icono, color, publico in PROGRAMAS:
            Programa.objects.update_or_create(
                nombre=nombre,
                defaults={
                    'descripcion': descripcion, 'icono': icono,
                    'color': color, 'publico_objetivo': publico, 'activo': True,
                },
            )

    def _cargar_noticias(self):
        for datos in NOTICIAS:
            fecha = timezone.now() - timedelta(days=datos['dias'])
            Noticia.objects.update_or_create(
                titulo=datos['titulo'],
                defaults={
                    'bajada': datos['bajada'], 'contenido': datos['contenido'],
                    'destacada': datos['destacada'], 'activa': True,
                    'fecha_publicacion': fecha,
                },
            )

    def _cargar_usuarios(self, establecimientos):
        for datos in USUARIOS:
            user, _ = User.objects.update_or_create(
                username=datos['username'],
                defaults={
                    'first_name': datos['first_name'],
                    'last_name': datos['last_name'],
                    'email': datos['email'],
                    'is_staff': datos['is_staff'],
                    'is_superuser': datos['is_superuser'],
                    'is_active': True,
                },
            )
            user.set_password(datos['password'])
            user.save(update_fields=['password'])

            grupo, _ = Group.objects.get_or_create(name=datos['grupo'])
            user.groups.add(grupo)

            Perfil.objects.update_or_create(
                usuario=user,
                defaults={
                    'rol': datos['rol'],
                    'establecimiento': establecimientos.get(datos['establecimiento']),
                    'telefono': datos['telefono'],
                },
            )

    def _cargar_oirs(self, establecimientos):
        for datos in OIRS:
            fecha = timezone.now() - timedelta(days=datos['dias'])
            respondida = fecha + timedelta(days=2) if datos.get('respuesta') else None
            defaults = {
                'tipo': datos['tipo'], 'estado': datos['estado'],
                'canal': datos['canal'],
                'nombre_solicitante': datos['nombre_solicitante'],
                'rut_solicitante': datos['rut_solicitante'],
                'email_solicitante': datos['email_solicitante'],
                'telefono_solicitante': datos['telefono_solicitante'],
                'establecimiento': establecimientos.get(datos['establecimiento']),
                'asunto': datos['asunto'], 'descripcion': datos['descripcion'],
                'respuesta': datos.get('respuesta', ''),
                'respondido_por': datos.get('respondido_por', ''),
                'fecha_limite': (fecha.date() + timedelta(days=15)),
            }
            obj, created = SolicitudOIRS.objects.get_or_create(
                folio=datos['folio'], defaults=defaults
            )
            if not created:
                for campo, valor in defaults.items():
                    setattr(obj, campo, valor)
                obj.save()
            SolicitudOIRS.objects.filter(pk=obj.pk).update(
                fecha_creacion=fecha,
                fecha_actualizacion=fecha,
                fecha_respuesta=respondida,
            )

    def _cargar_encuestas(self, establecimientos):
        for (folio, est, trato, espera, info, infra, general,
             rango, genero, pueblo, comentario, dias) in ENCUESTAS:
            fecha = timezone.now() - timedelta(days=dias)
            obj, created = EncuestaSatisfaccion.objects.get_or_create(
                folio=folio,
                defaults={
                    'establecimiento': establecimientos.get(est),
                    'trato_personal': trato, 'tiempo_espera': espera,
                    'informacion_recibida': info, 'infraestructura': infra,
                    'satisfaccion_general': general, 'rango_edad': rango,
                    'genero': genero, 'pueblo_originario': pueblo,
                    'comentario': comentario,
                },
            )
            if not created:
                obj.establecimiento = establecimientos.get(est)
                obj.trato_personal = trato
                obj.tiempo_espera = espera
                obj.informacion_recibida = info
                obj.infraestructura = infra
                obj.satisfaccion_general = general
                obj.rango_edad = rango
                obj.genero = genero
                obj.pueblo_originario = pueblo
                obj.comentario = comentario
                obj.save()
            EncuestaSatisfaccion.objects.filter(pk=obj.pk).update(fecha_creacion=fecha)
