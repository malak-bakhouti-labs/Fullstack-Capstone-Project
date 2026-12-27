"""HTTPS deployment configuration for the Render demonstration service."""
import os
from .settings import *  # noqa: F403

SECRET_KEY = os.environ['DJANGO_SECRET_KEY']
DEBUG = False
ALLOWED_HOSTS = [os.environ['RENDER_EXTERNAL_HOSTNAME'], 'localhost', '127.0.0.1']
CSRF_TRUSTED_ORIGINS = [os.environ['RENDER_EXTERNAL_URL']]
SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
SECURE_SSL_REDIRECT = True
SECURE_HSTS_SECONDS = 3600
SECURE_HSTS_INCLUDE_SUBDOMAINS = True
SECURE_HSTS_PRELOAD = False
STATIC_URL = '/static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'  # noqa: F405
MIDDLEWARE = [MIDDLEWARE[0], 'whitenoise.middleware.WhiteNoiseMiddleware', *MIDDLEWARE[1:]]  # noqa: F405
# SQLite intentionally uses an ephemeral database for the educational free-tier demo.
