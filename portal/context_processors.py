"""Datos disponibles en todas las plantillas del portal."""
from django.conf import settings


def configuracion_portal(request):
    """Expone el modo demostración para avisar que los datos son ficticios."""
    return {
        'demo_mode': getattr(settings, 'DEMO_MODE', False),
    }
