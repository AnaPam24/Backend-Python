# MongoEngine install
    - http://docs.mongoengine.org/
    - pip install django-mongoengine
    - Settings configuration example:
        MONGODB_DATABASES = {
            'default': {
                # https://programmer.group/development-of-django-configuration-and-use-of-mongodb.html
                'ENGINE': None,
                'NAME': env('MONGODB_DEFAULT_NAME'),
                'USER': env('MONGODB_DEFAULT_USER'),
                'PASSWORD': env('MONGODB_DEFAULT_PASSWORD'),
                'HOST': env('MONGODB_DEFAULT_HOST'),
                'PORT': env('MONGODB_DEFAULT_PORT'),
                'TZ': True
            }
        }
    - Query example with custom json response class:
        from accountancy_api.models import TmpExportSae
        from cronosv2.utils.custom_response import CustomResponse
        from accountancy_api.serializers.tmp_export_sae import TmpExportSaeGetSerializer

        result = TmpExportSae.objects.all()
        serializer = TmpExportSaeGetSerializer(result, many=True)
        response = CustomResponse(data=serializer.data, status_code=status.HTTP_201_CREATED)
        return response.json()

# Firebird install
    - https://pypi.org/project/django-firebird/
    - pip install django-firebird
    - pip install fdb
    - https://github.com/nakagami/djfirebirdsql
    - pip install firebirdsql djfirebirdsql
    - Settings configuration example:
        DATABASES = {
            'aspel': {
                # 'ENGINE': 'firebird',
                'ENGINE': 'djfirebirdsql',
                'NAME': env('FIREBIRD_DEFAULT_NAME'),
                'USER': env('FIREBIRD_DEFAULT_USER'),  # Your db user
                'PASSWORD': env('FIREBIRD_DEFAULT_PASSWORD'),  # db user password
                'HOST': env('FIREBIRD_DEFAULT_HOST'),  # Your host machine
                'PORT': env('FIREBIRD_DEFAULT_PORT'),  # If is empty, use default 3050
                'OPTIONS': {'charset': 'ISO8859_1'}
            }
        }

# Interactive online project documentation
    - https://swagger.io/

# Automatic deployment
    - https://programadorwebvalencia.com/gitlab-despliegue-automatico-con-django/

# Load fixtures
    -  py .\cronosv2\manage.py createsuperuser
    -  py .\cronosv2\manage.py generic_fixtures
    -  py .\cronosv2\manage.py user_fixtures
    -  py .\cronosv2\manage.py erp_fixtures
    -  py .\cronosv2\manage.py migrate_supplies