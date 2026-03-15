import this

from drf_yasg import openapi
from drf_yasg.utils import swagger_auto_schema
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from ...serializers.user.line_user_profile import QuoterLinesGetSerializer
from cronosv2.utils.custom_response import CustomResponse
from rest_framework import status
from django.http import Http404
from rest_framework.exceptions import ValidationError
from generic_api.models import LineUserProfiles, Line


class UserLinesAPIViewDetail(APIView):

    permission_classes = [IsAuthenticated]

    @staticmethod
    def get_lines(data: list):
        """
        Save a new user with basic information

        Args:

        Returns:
            obj
                The new user object

        Raises:
            AnyError: If anything bad happens.

        """
        result = {}
        serializer = QuoterLinesGetSerializer(data=data)
        if serializer.is_valid():
            user_lines_results = LineUserProfiles.objects.filter(user_profile_id=serializer.data['user_profile_id'])

            for line in user_lines_results:
                this_line = Line.objects.get(pk=line.line_id)
                result.update({this_line.name: line.line_id})

            return result
        else:
            raise ValidationError(serializer.errors)

    @swagger_auto_schema(
        responses={200: 'Success', 409: 'Conflict', 400: 'Bad Request', 500: 'Internal Error Server'},
        manual_parameters=[openapi.Parameter('id', in_=openapi.IN_QUERY, type=openapi.TYPE_INTEGER)]
    )
    def get(self, request, pk, format=None):
        """Get all user lines

        Args:
            pk: ``int``: User profile id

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
        # QueryDict is INMUTABLE but its copy doesn't
        request_data = request.data.copy()
        request_data['user_profile_id'] = pk

        result = self.get_lines(request_data)
        return CustomResponse(data=result, status=status.HTTP_200_OK).json()
