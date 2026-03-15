"""cronosv2 URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/dev/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
import environ
from django.contrib import admin
from django.contrib.auth.decorators import login_required
from django.urls import path, include
from rest_framework_simplejwt import views as jwt_views
from django.views import debug
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi
from .utils.custom_token_claims import MyTokenObtainPairView

env = environ.Env()
environ.Env.read_env()

public_patterns = [
    # TOKEN URL's
    # path('api/token/', jwt_views.TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/', MyTokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', jwt_views.TokenRefreshView.as_view(), name='token_refresh')
]

private_patterns = [
    # Import GENERIC URL's
    path('api/', include('generic_api.urls.currency')),
    path('api/', include('generic_api.urls.language')),
    path('api/', include('generic_api.urls.unit')),
    path('api/', include('generic_api.urls.line')),
    path('api/', include('generic_api.urls.product_category')),
    path('api/', include('generic_api.urls.product')),
    # Import USER URL's
    path('api/', include('user_api.urls.user')),
    path('api/', include('user_api.urls.register')),
    path('api/', include('user_api.urls.user_type')),
    path('api/', include('user_api.urls.user_configuration')),
    path('api/', include('user_api.urls.user_profile')),
    path('api/', include('user_api.urls.mongo_db.user_validate')),
    # Import QUOTER URL's
    path('api/', include('quoter_api.urls.user.line_user_profile')),
    path('api/', include('quoter_api.urls.user.new')),
    path('api/', include('quoter_api.urls.user.product')),
    path('api/', include('quoter_api.urls.user.product_category')),
    # Import PRODUCT SPECIFICATIONS URL's
    # Import ORDER URL's
    path('api/', include('order_api.urls.dat_order')),
    # Import OP URL's
    path('api/', include('op_api.urls.dat_op')),
    # Import ERP URL's
    path('api/', include('erp_api.urls.price_list')),
    path('api/', include('erp_api.urls.user.price_list')),
    # Import accountancy URL's
    path('api/', include('accountancy_api.urls.tmp_export_sae'))
]

private_patterns += public_patterns

schema_view_public = get_schema_view(
    openapi.Info(
        title="Cronos API",
        default_version='v1',
        description="Cronos API description",
        terms_of_service="https://www.google.com/policies/terms/",
        contact=openapi.Contact(email="enrique.tejedor@gabin.com.mx"),
        license=openapi.License(name="BSD License")
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
    patterns=public_patterns
)

schema_view_private = get_schema_view(
    openapi.Info(
        title="Cronos API",
        default_version='v1',
        description="Cronos API description",
        terms_of_service="https://www.google.com/policies/terms/",
        contact=openapi.Contact(email="enrique.tejedor@gabin.com.mx"),
        license=openapi.License(name="BSD License")
    ),
    public=False,
    permission_classes=(permissions.IsAdminUser,),
    patterns=private_patterns
)

# All patterns
urlpatterns = [
    # WEB URL:
    path('', debug.default_urlconf),
    # ADMIN URL:
    path('accounts/', admin.site.urls),
    # Documentation PRIVATE (all end-points):
    path('api/private/docs/', login_required(
        schema_view_private.with_ui('redoc', cache_timeout=0)),
        name='private-swagger'),
    # Documentation PUBLIC (only public end-points): redoc swagger
    path('api/public/docs/', schema_view_public.with_ui('swagger', cache_timeout=0), name='public-swagger')
]

urlpatterns += private_patterns
path('api/private/docs/', login_required(schema_view_private.with_ui('redoc', cache_timeout=0)), name='private-swagger')
path('api/public/docs/', schema_view_public.with_ui('swagger', cache_timeout=0), name='public-swagger')