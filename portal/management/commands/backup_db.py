"""Copia la base de datos de forma segura, incluso con el servidor encendido."""
from pathlib import Path
import sqlite3

from django.conf import settings
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = 'Crea db_portable.sqlite3 con una copia íntegra de la base de datos.'

    def add_arguments(self, parser):
        parser.add_argument('--output', default='db_portable.sqlite3',
                            help='Nombre del archivo de copia.')

    def handle(self, *args, **options):
        origen = Path(settings.DATABASES['default']['NAME'])
        destino = Path(options['output'])
        if not destino.is_absolute():
            destino = Path.cwd() / destino

        with sqlite3.connect(origen) as src, sqlite3.connect(destino) as dst:
            src.backup(dst)

        self.stdout.write(self.style.SUCCESS(
            f'Copia segura creada: {destino} '
            f'({destino.stat().st_size} bytes)'
        ))
