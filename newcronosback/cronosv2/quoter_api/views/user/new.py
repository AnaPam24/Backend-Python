from user_api.views.register import RegisterAPIView
from user_api.views.user_configuration import UserConfigurationAPIView
from user_api.views.user_profile import UserProfileAPIView
from cronosv2.utils.custom_response import CustomResponse
from rest_framework.views import APIView
from rest_framework import status
from rest_framework.permissions import AllowAny
from django.db import transaction
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi


class NewQuoterUserAPIView(APIView):

    permission_classes = [AllowAny]

    @swagger_auto_schema(
        responses={200: 'Success', 409: 'Conflict', 400: 'Bad Request', 500: 'Internal Error Server'},
        request_body=openapi.Schema(
            required=['username', 'password', 'password2', 'email', 'first_name', 'last_name', 'currency_id',
                      'language_id', 'unit_id', 'type_id'],
            type=openapi.TYPE_OBJECT,
            properties={
                'username': openapi.Schema(type=openapi.TYPE_STRING, description='User username'),
                'password': openapi.Schema(type=openapi.TYPE_STRING, description='Account password'),
                'password2': openapi.Schema(type=openapi.TYPE_STRING, description='Confirm user password'),
                'email': openapi.Schema(type=openapi.TYPE_STRING, description='User unique email'),
                'first_name': openapi.Schema(type=openapi.TYPE_STRING, description='User first name'),
                'last_name': openapi.Schema(type=openapi.TYPE_STRING, description='User last name'),
                'currency_id': openapi.Schema(type=openapi.TYPE_INTEGER,
                                              description='Valid currency id (currencies catalog)', default=1),
                'language_id': openapi.Schema(type=openapi.TYPE_INTEGER,
                                              description='Valid language id (languages catalog)', default=1),
                'unit_id': openapi.Schema(type=openapi.TYPE_INTEGER,
                                          description='Valid unit id (currencies unit)', default=1),
                'mongo_id': openapi.Schema(type=openapi.TYPE_STRING, description='Valid mongo id'),
                'type_id': openapi.Schema(type=openapi.TYPE_INTEGER,
                                          description='Valid user type id (user types catalog)', default=1),
                'sae_client': openapi.Schema(type=openapi.TYPE_STRING, description='SAE uuid'),
                'alias': openapi.Schema(type=openapi.TYPE_STRING, description='Alias name for this user'),
                'is_active': openapi.Schema(type=openapi.TYPE_INTEGER, description='Active or inactiva user', default=1)
            }
        )
    )
    @transaction.atomic
    def post(self, request, format=None):
        """Create a new quoter user with full information

        Args:
            request: A ``dict`` with the following keys:
                'username': ``str``: description,
                'password': ``str``: description,
                'password2': ``str``: description,
                'email': ``str``: description,
                'first_name': ``str``: description,
                'last_name': ``str``: description,
                'currency_id': ``int``: description,
                'language_id': ``int``: description,
                'unit_id': ``int``: description,
                'mongo_id': ``str``: `(Optional)`description,
                'type_id': ``int``: description,
                'sae_client': ``str``: `(Optional)`description,
                'alias': ``str``: `(Optional)`description,
                'is_active': ``int``: `(Optional)` description

        Returns:
            response: ``json``: A ``dict`` with the following keys
                'status': ``bool``: description,
                'code': ``int``: Response Code,
                'message': ``str``: Response message,
                'error_type': ``str``:: Error type (if exists),
                'errors': ``list``: Error list (if exists),
                'data': ``list``: List of created models

        Raises:
            ValidationError: Empty required attributes or already exists this register
            Http404: Some related model not found
            PermissionDenied: Denied access this endpoint
            NotAuthenticated: Need token for this request

        Notes:
            https://ribokit.github.io/docs/text/

        """
        final_result = {}
        # QueryDict is INMUTABLE but its copy doesn't
        request_data = request.data.copy()

        # User basic data
        with transaction.atomic():
            new_user = RegisterAPIView.save_new_basic_user(request_data)
            request_data['user_id'] = int(new_user['pk'])
            final_result['basic_user'] = new_user

            # User basic configuration
            with transaction.atomic():
                user_configuration = UserConfigurationAPIView.save_configuration(request_data)
                final_result['user_configuration'] = user_configuration

                # User profile
                with transaction.atomic():
                    user_profile = UserProfileAPIView.save_user_profile(request_data)
                    final_result['user_profile'] = user_profile

        response = CustomResponse(data=final_result, status_code=status.HTTP_201_CREATED)
        return response.json()
