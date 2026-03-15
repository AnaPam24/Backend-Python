from drf_yasg import openapi
from drf_yasg.utils import swagger_auto_schema
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from ...serializers.user.product_category import QuoterProductCategoriesGetSerializer
from cronosv2.utils.custom_response import CustomResponse
from rest_framework import status
from rest_framework.exceptions import ValidationError
from .line_user_profile import UserLinesAPIViewDetail
from generic_api.models import ProductCategory


class UserProductCategoriesAPIViewDetail(APIView):

    permission_classes = [IsAuthenticated]

    @staticmethod
    def get_user_product_categories(data: list):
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
        serializer = QuoterProductCategoriesGetSerializer(data=data)
        if serializer.is_valid():
            # User product LINES!!
            user_lines = UserLinesAPIViewDetail.get_lines(data)
            for line, line_id in user_lines.items():
                categories = ProductCategory.objects.filter(line_id=4, lft__gt=1)
                my_list = []
                for category in categories:
                    my_list.append((category.name, category.id), )

                result.update({line: dict(my_list)})

            return result
        else:
            raise ValidationError(serializer.errors)

    @swagger_auto_schema(
        responses={200: 'Success', 409: 'Conflict', 400: 'Bad Request', 500: 'Internal Error Server'},
        manual_parameters=[openapi.Parameter('id', in_=openapi.IN_QUERY, type=openapi.TYPE_INTEGER)]
    )
    def get(self, request, pk, format=None):
        """Get all user product categories

        Args:
            request: A ``dict`` with the following keys:
                'user_id': ``int``: Internal user id,
                'profile_id': ``int``: Internal user profile id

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
        request_data = request.data.copy()
        request_data['user_profile_id'] = pk

        result = self.get_user_product_categories(request_data)
        return CustomResponse(data=result, status=status.HTTP_200_OK).json()

