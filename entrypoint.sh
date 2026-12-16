#!/bin/sh
# Arranque del contenedor: migra, carga datos de demostración y lanza Gunicorn.
set -e

python manage.py migrate --noinput

# En producción real se recomienda DJANGO_SEED_DEMO=0.
if [ "${DJANGO_SEED_DEMO:-1}" = "1" ]; then
    python manage.py seed_datos || true
fi

exec gunicorn dsm_project.wsgi:application \
    --bind "0.0.0.0:${PORT:-8000}" \
    --workers "${GUNICORN_WORKERS:-2}" \
    --timeout "${GUNICORN_TIMEOUT:-120}" \
    --access-logfile - \
    --error-logfile -
