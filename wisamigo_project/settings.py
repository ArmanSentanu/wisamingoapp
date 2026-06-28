import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = os.environ.get('SECRET_KEY', 'django-insecure-wisamigo-required-account-key')
DEBUG = os.environ.get('DEBUG', 'False') == 'True'

ALLOWED_HOSTS = ['*']
CSRF_TRUSTED_ORIGINS = [
    'https://*.railway.app',
    'https://*.up.railway.app',
    'http://localhost:8000',
    'http://127.0.0.1:8000',
]

# Tambahkan dari env jika ada (custom domain)
if os.environ.get('RAILWAY_STATIC_URL'):
    CSRF_TRUSTED_ORIGINS.append(os.environ.get('RAILWAY_STATIC_URL'))

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'travel',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',  # whitenoise untuk static files
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'wisamigo_project.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'wisamigo_project.wsgi.application'

# ---- DATABASE: MySQL via Railway ----
# Railway menyediakan MYSQL_URL atau variabel terpisah
MYSQL_URL = os.environ.get('MYSQL_URL') or os.environ.get('DATABASE_URL')

if MYSQL_URL and MYSQL_URL.startswith('mysql'):
    import dj_database_url
    DATABASES = {
        'default': dj_database_url.parse(MYSQL_URL, conn_max_age=600)
    }
else:
    # Fallback: variabel terpisah dari Railway MySQL plugin
    DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.mysql',
            'NAME': os.environ.get('MYSQLDB', os.environ.get('MYSQL_DATABASE', 'wisamigo_db')),
            'USER': os.environ.get('MYSQLUSER', os.environ.get('MYSQL_USER', 'root')),
            'PASSWORD': os.environ.get('MYSQLPASSWORD', os.environ.get('MYSQL_PASSWORD', '')),
            'HOST': os.environ.get('MYSQLHOST', os.environ.get('MYSQL_HOST', '127.0.0.1')),
            'PORT': os.environ.get('MYSQLPORT', os.environ.get('MYSQL_PORT', '3306')),
            'OPTIONS': {
                'charset': 'utf8mb4',
            },
        }
    }

AUTH_PASSWORD_VALIDATORS = []

LANGUAGE_CODE = 'id'
TIME_ZONE = 'Asia/Makassar'
USE_I18N = True
USE_TZ = True

# ---- STATIC FILES dengan WhiteNoise ----
STATIC_URL = '/static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'
STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# Session pakai cookie (tidak butuh tabel django_session)
SESSION_ENGINE = 'django.contrib.sessions.backends.signed_cookies'

MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

# ---- GEMINI API KEY ----
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "")
