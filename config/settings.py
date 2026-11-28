"""
Django settings for config project.
"""

import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# Serverda SECRET_KEY va DEBUG muhit o'zgaruvchisidan olinadi.   # <-- O'ZGARDI
SECRET_KEY = os.environ.get(
    "DJANGO_SECRET_KEY",
    "django-insecure-n9cnon)#vk@$waf(6id1-d$k3nttrdzc8z^_o281i55wr6_3-f",
)

DEBUG = os.environ.get("DJANGO_DEBUG", "1") == "1"                # <-- O'ZGARDI

ALLOWED_HOSTS = [                                                  # <-- O'ZGARDI
    "127.0.0.1",
    "localhost",
    "sizning-domen.uz",        # domeningizni yozing
    "www.sizning-domen.uz",
]

CSRF_TRUSTED_ORIGINS = [                                           # <-- O'ZGARDI
    "https://sizning-domen.uz",
    "https://www.sizning-domen.uz",
]

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    'taxi',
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

ROOT_URLCONF = 'config.urls'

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

WSGI_APPLICATION = 'config.wsgi.application'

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

LANGUAGE_CODE = 'uz'                 # <-- O'ZGARDI
TIME_ZONE = 'Asia/Tashkent'          # <-- O'ZGARDI
USE_I18N = True
USE_TZ = True

STATIC_URL = 'static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'   # <-- O'ZGARDI (serverga chiqarishda kerak)

MAILERS = {
    'default': {
        'BACKEND': 'django.core.mail.backends.console.EmailBackend',
    },
}

BEHIND_PROXY = os.environ.get("BEHIND_PROXY", "0") == "1"
ADMIN_URL = os.environ.get("DJANGO_ADMIN_URL", "admin/")