import os
from environs import Env
env = Env()
env.read_env()

DEBUG = env.bool('DEBUG', True)

engine_db = env.str('ENGINE_DB')

host_db = env.str('HOST_DB')

port_db = env.str('PORT_DB')

name_db = env.str('NAME_DB')

user_db = env.str('USER_DB')

password_db = env.str('PASSWORD_DB')

SECRET_KEY = env.str('SECRET_KEY_DB')

DATABASES = {
    'default': {
        'ENGINE': engine_db,
        'HOST': host_db,
        'PORT': port_db,
        'NAME': name_db,
        'USER': user_db,
        'PASSWORD': password_db,
    }
}

INSTALLED_APPS = ['datacenter']

ROOT_URLCONF = 'project.urls'

ALLOWED_HOSTS = ['*']


BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [os.path.join(BASE_DIR, 'templates')],
        'APP_DIRS': True,
    },
]


USE_L10N = True

LANGUAGE_CODE = 'ru-ru'

TIME_ZONE = 'Europe/Moscow'

USE_TZ = True

DEFAULT_AUTO_FIELD = 'django.db.models.AutoField'
