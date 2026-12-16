"""
Django settings for DSM Padre Las Casas portal.
"""
import os
import socket
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# La clave se puede cambiar sin tocar el código:
#   set DJANGO_SECRET_KEY=una-clave-larga-y-secreta
SECRET_KEY = os.environ.get(
    'DJANGO_SECRET_KEY',
    'dsm-padre-las-casas-2026-portal-secretkey-change-in-production',
)

# En local se mantiene DEBUG=True. En AWS se define DJANGO_DEBUG=0.
DEBUG = os.environ.get('DJANGO_DEBUG', '1') == '1'

# Aviso "datos de demostración" en el portal. Los datos cargados con
# seed_datos son ficticios; en producción se define DJANGO_DEMO=0.
DEMO_MODE = os.environ.get('DJANGO_DEMO', '1') == '1'

# ALLOWED_HOSTS configurable por variable de entorno.
ALLOWED_HOSTS = [
    host.strip()
    for host in os.environ.get('DJANGO_ALLOWED_HOSTS', '*').split(',')
    if host.strip()
]

CSRF_TRUSTED_ORIGINS = [
    'https://*.devtunnels.ms',
    'https://*.ngrok-free.app',
    'https://*.trycloudflare.com',
    # AWS App Runner, Elastic Beanstalk y dominios de AWS
    'https://*.awsapprunner.com',
    'https://*.elasticbeanstalk.com',
    'https://*.amazonaws.com',
    'http://localhost:8000',
    'http://127.0.0.1:8000',
    'http://0.0.0.0:8000',
]

# Ultra portabilidad: si el portal se abre desde otra PC de la misma red
# (por ejemplo http://192.168.1.50:8000), se agrega automáticamente la IP local.
def _ip_lan():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(('8.8.8.8', 80))  # no envía datos, solo elige la ruta
        return s.getsockname()[0]
    except Exception:
        return None
    finally:
        s.close()


_ip = _ip_lan()
if _ip:
    CSRF_TRUSTED_ORIGINS.append(f'http://{_ip}:8000')

# Orígenes extra opcionales: set DJANGO_CSRF_ORIGINS=http://ip:8000,http://otro:8000
_extra_origenes = os.environ.get('DJANGO_CSRF_ORIGINS', '')
if _extra_origenes:
    CSRF_TRUSTED_ORIGINS.extend(
        origen.strip() for origen in _extra_origenes.split(',') if origen.strip()
    )

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'portal',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

# WhiteNoise sirve los archivos estáticos en producción (AWS, Docker, etc.).
# Es opcional en local: si no está instalado, el proyecto sigue funcionando.
try:
    import whitenoise  # noqa: F401
except ImportError:
    whitenoise = None
else:
    MIDDLEWARE.insert(1, 'whitenoise.middleware.WhiteNoiseMiddleware')

ROOT_URLCONF = 'dsm_project.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': False,  # Los loaders explícitos ya incluyen app_directories
        'OPTIONS': {
            # Sin caché de plantillas: los cambios se ven al recargar el navegador.
            'loaders': [
                ('django.template.loaders.filesystem.Loader', [BASE_DIR / 'templates']),
                ('django.template.loaders.app_directories.Loader',),
            ],
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
                'portal.context_processors.configuracion_portal',
            ],
        },
    },
]

WSGI_APPLICATION = 'dsm_project.wsgi.application'

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

LANGUAGE_CODE = 'es-cl'
TIME_ZONE = 'America/Santiago'
USE_I18N = True
USE_TZ = True

STATIC_URL = '/static/'
STATICFILES_DIRS = [BASE_DIR / 'static']
STATIC_ROOT = BASE_DIR / 'staticfiles'

MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

if whitenoise is not None:
    STORAGES = {
        'default': {
            'BACKEND': 'django.core.files.storage.FileSystemStorage',
        },
        'staticfiles': {
            'BACKEND': 'whitenoise.storage.CompressedStaticFilesStorage',
        },
    }

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

LOGIN_URL = '/funcionarios/login/'
LOGIN_REDIRECT_URL = '/funcionarios/dashboard/'
LOGOUT_REDIRECT_URL = '/'

# Seguridad para túneles y AWS (HTTPS).
# En local con HTTP se mantienen en False; en producción se activan con
#   set DJANGO_SECURE_COOKIES=1   (macOS/Linux: export DJANGO_SECURE_COOKIES=1)
_COOKIES_SEGURAS = os.environ.get(
    'DJANGO_SECURE_COOKIES', '0' if DEBUG else '1'
) == '1'
CSRF_COOKIE_SECURE = _COOKIES_SEGURAS
SESSION_COOKIE_SECURE = _COOKIES_SEGURAS
SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')
USE_X_FORWARDED_HOST = True
