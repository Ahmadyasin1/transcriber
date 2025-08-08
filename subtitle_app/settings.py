"""
Django settings for subtitle_app project.
"""

from pathlib import Path

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent

"""
Configuration values for the Django project are now primarily driven by
environment variables where possible.  This makes it much easier to
deploy the application to different environments (for example, when
running behind a load balancer on AWS) without having to modify
source code.  Reasonable defaults are provided for local development.

The following environment variables are honoured:

```
SECRET_KEY        – secret used for cryptographic signing.  If not
                     provided, the previous hard‑coded development
                     value is used.  **Always set this in production!**
DEBUG             – set to 'True' to enable debug mode, anything
                     else disables it.  Defaults to True for
                     backwards compatibility.  In production this
                     should be set to 'False'.
ALLOWED_HOSTS     – comma separated list of hostnames/IPs that
                     Django will respond to.  If unset the default
                     remains 'localhost,127.0.0.1,0.0.0.0'.  See
                     https://docs.djangoproject.com/en/stable/ref/settings/#allowed-hosts.

You can add further environment driven configuration here as your
deployment evolves (e.g. database connection strings, CORS settings
or CSRF trusted origins).
"""

import os  # noqa: E402  # imported here to read environment variables

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = os.getenv('SECRET_KEY', 'django-insecure-your-secret-key-change-in-production')

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = os.getenv('DEBUG', 'True').lower() in ('true', '1', 'yes')

# A comma separated list of hosts/domains this Django site can serve.
allowed_hosts_env = os.getenv('ALLOWED_HOSTS', 'localhost,127.0.0.1,0.0.0.0')
ALLOWED_HOSTS = [host.strip() for host in allowed_hosts_env.split(',') if host.strip()]

# Application definition
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'corsheaders',
    'subtitles',
]

MIDDLEWARE = [
    'corsheaders.middleware.CorsMiddleware',
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'subtitle_app.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'subtitle_app.wsgi.application'

# Database
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# Password validation
AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]

# Internationalization
LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True

# Static files (CSS, JavaScript, Images)
STATIC_URL = '/static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'
STATICFILES_DIRS = [
    BASE_DIR / 'static',
]

# Media files
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

# Default primary key field type
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# CORS settings
CORS_ALLOW_ALL_ORIGINS = True  # Only for development

# File upload settings
FILE_UPLOAD_MAX_MEMORY_SIZE = 100 * 1024 * 1024  # 100MB
DATA_UPLOAD_MAX_MEMORY_SIZE = 100 * 1024 * 1024  # 100MB

# Celery settings (if needed for background tasks)
CELERY_BROKER_URL = 'redis://localhost:6379'
CELERY_RESULT_BACKEND = 'redis://localhost:6379'

# OpenAI API key (set this in environment variable)
OPENAI_API_KEY = os.getenv('OPENAI_API_KEY', '')

# Whisper model configuration with GPU optimization
WHISPER_MODEL_SIZE = 'large'  # Will auto-upgrade to large-v3 on GPU, downgrade to medium on CPU
WHISPER_FALLBACK_MODELS = ['medium', 'base', 'small']  # Fallback options if primary model fails

# GPU and performance settings
WHISPER_USE_GPU = True  # Enable GPU utilization when available
WHISPER_COMPUTE_TYPE_GPU = 'float16'  # Use float16 for GPU efficiency
WHISPER_COMPUTE_TYPE_CPU = 'int8'  # Use int8 for CPU efficiency
