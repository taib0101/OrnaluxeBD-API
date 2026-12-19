from swagger import SPECTACULAR_DEFAULTS
from datetime import timedelta 
from dotenv import load_dotenv
from typing import Dict, Any
from pathlib import Path
import dj_database_url
import toml
import os

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent

ENV_PATH = os.path.join(os.getenv('ENV_FILE_PATH', BASE_DIR), '.env')
load_dotenv(ENV_PATH)

TOML_ENV_PATH = os.path.join(os.getenv('ENV_FILE_PATH', BASE_DIR), "env.toml")
TOML_CONFIG = toml.load(TOML_ENV_PATH)


# Quick-start development settings - unsuitable for production
# See https://docs.djangoproject.com/en/5.2/howto/deployment/checklist/

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = TOML_CONFIG['environment_variables']['SECRET_KEY']

ALLOWED_HOSTS = ["*"]

# Application definition
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    'rest_framework',
    'drf_spectacular',
    'rest_framework_simplejwt',

    'src',
    'scripts',

    'swagger',

    'django_extensions'
]

SWAGGER_SETTINGS = {
    'SECURITY_DEFINITIONS': {
        'kyc': {
            'type': 'apiKey',
            'name': 'Authorization',
            'in': 'header',
            'description': 'Enter: kyc <your_token>',
        }
    },
    'USE_SESSION_AUTH': False,
}

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'backend.urls'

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

WSGI_APPLICATION = 'backend.wsgi.application'


# Password validation
# https://docs.djangoproject.com/en/5.2/ref/settings/#auth-password-validators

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
# https://docs.djangoproject.com/en/5.2/topics/i18n/

LANGUAGE_CODE = 'en-us'

TIME_ZONE = 'UTC'

USE_I18N = True

USE_TZ = True


# Static files (CSS, JavaScript, Images)
# https://docs.djangoproject.com/en/5.2/howto/static-files/

STATIC_URL = 'static/'

# Default primary key field type
# https://docs.djangoproject.com/en/5.2/ref/settings/#default-auto-field

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# Django Rest Framework
# Edited By Taib, Inspired By: https://github.com/tfranzel/drf-spectacular/?tab=readme-ov-file
REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": [
        "rest_framework_simplejwt.authentication.JWTAuthentication",
    ],
    "DEFAULT_SCHEMA_CLASS": "drf_spectacular.openapi.AutoSchema",
    "EXCEPTION_HANDLER": "src.supports.handlers.handle_result",

    # "DEFAULT_PERMISSION_CLASSES": [
    #     "rest_framework.permissions.IsAuthenticated",
    # ],
}

LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'filters': {},

    'formatters': {
        'console': {
            'format': '%(levelname)s | %(asctime)s | %(filename)s |'
                      ' %(module)s:%(funcName)s:%(lineno)d |'
                      ' %(message)s',
            'datefmt': "%Y-%m-%d %H:%M:%S",
        },
    },

    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
            'formatter': 'console',
        },
    },

    'loggers': {
        '': {
            'level': TOML_CONFIG["environment_variables"]["LOG_LEVEL"],
            'handlers': ['console'],
            'propagate': False
        },

        'general': {
            'handlers': ['console'],
            'level': TOML_CONFIG["environment_variables"]["LOG_LEVEL"],
            'propagate': False,
        },

        'django': {
            'handlers': ['console'],
            'level': TOML_CONFIG["environment_variables"]["DJANGO_LOG_LEVEL"],
            'propagate': False,
        },

        'django.db.backends': {
            'handlers': ['console'],
            'level': TOML_CONFIG["environment_variables"]["DJANGO_LOG_LEVEL"],
            'propagate': False,
        },

        'django.template': {
            'handlers': ['console'],
            'level': TOML_CONFIG["environment_variables"]["DJANGO_LOG_LEVEL"],
            'propagate': False,
        },
    },
}

# Django Rest Framework Spectacular 
SPECTACULAR_SETTINGS: Dict[str, Any] = SPECTACULAR_DEFAULTS

SECRET_TOKEN_KEY = (
    os.getenv("DEVELOPMENT_SECRET_TOKEN_KEY")
    if os.getenv("ENVIRONMENT") == "Development" 
    else os.getenv("PRODUCTION_SECRET_TOKEN_KEY")
)

SECRET_TOKEN_ALGO = (
    os.getenv("DEVELOPMENT_SECRET_TOKEN_ALGO")
    if os.getenv("ENVIRONMENT") == "Development" 
    else os.getenv("PRODUCTION_SECRET_TOKEN_ALGO")
)

HOST = (
    os.getenv("DEVELOPMENT_HOST") 
    if os.getenv("ENVIRONMENT") == "Development" 
    else os.getenv("PRODUCTION_HOST")
)

BIND_PORT = (
    int(os.getenv("DEVELOPMENT_BIND_PORT")) 
    if os.getenv("ENVIRONMENT") == "Development" 
    else int(os.getenv("PRODUCTION_BIND_PORT"))
)

DATABASES = {
    'default': dj_database_url.config(
        default=(
            os.getenv("DEVELOPMENT_DATABASE_URL")
            if os.getenv("ENVIRONMENT") == "Development" 
            else os.getenv("PRODUCTION_DATABASE_URL")
        ), # local host: postgres://root:1234@localhost:5432/mydatabase
        conn_max_age=None # keeps single connection for all quires + transactions session
    )
}

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = (
    True
    if os.getenv("ENVIRONMENT") == "Development"
    else os.getenv("PRODUCTION_DATABASE_URL")
)
