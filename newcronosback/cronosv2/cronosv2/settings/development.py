from .common import *
import pymysql
import mongoengine

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = env('DEVELOPMENT_SECRET_KEY', default='unsafe-secret-key')

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = env('DEVELOPMENT_DEBUG', default=True)

SEND_BROKEN_LINK_EMAILS = False

# Database
# https://docs.djangoproject.com/en/dev/ref/settings/#databases

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': env('MYSQL_DEFAULT_NAME'),
        'USER': env('MYSQL_DEFAULT_USER'),
        'PASSWORD': env('MYSQL_DEFAULT_PASSWORD'),
        'HOST': env('MYSQL_DEFAULT_HOST'),
        'PORT': env('MYSQL_DEFAULT_PORT'),
        'OPTIONS': {
            'sql_mode': 'STRICT_TRANS_TABLES',
        },
        'ATOMIC_REQUESTS': env('MYSQL_ATOMIC_REQUESTS', default=True),
    },
    'aspel': {
        'ENGINE': 'djfirebirdsql',
        'NAME': env('FIREBIRD_DEFAULT_NAME'),
        'USER': env('FIREBIRD_DEFAULT_USER'),  # Your db user
        'PASSWORD': env('FIREBIRD_DEFAULT_PASSWORD'),  # db user password
        'HOST': env('FIREBIRD_DEFAULT_HOST'),  # Your host machine
        'PORT': env('FIREBIRD_DEFAULT_PORT'),  # If is empty, use default 3050
        'OPTIONS': {'charset': 'ISO8859_1'}
    }
}

MONGODB_DATABASES = {
    'default': {
        # https://programmer.group/development-of-django-configuration-and-use-of-mongodb.html
        'name': env('MONGODB_DEFAULT_NAME'),
        'username': env('MONGODB_DEFAULT_USER'),
        'password': env('MONGODB_DEFAULT_PASSWORD'),
        'host': env('MONGODB_DEFAULT_HOST'),
        'port': int(env('MONGODB_DEFAULT_PORT')),
        'tz_aware': True
    }
}

# Fake PyMySQL’s version and install as MySQLdb
pymysql.version_info = (1, 4, 2, 'final', 0)
pymysql.install_as_MySQLdb()

DEBUG_PROPAGATE_EXCEPTIONS = True

INTERNAL_IPS = ('127.0.0.1', 'localhost',)

ALLOWED_HOSTS = ['127.0.0.1', 'localhost', 'http://localhost:3000']

CORS_ORIGIN_ALLOW_ALL = True

CORS_ORIGIN_WHITELIST = ['http://localhost:3000']
