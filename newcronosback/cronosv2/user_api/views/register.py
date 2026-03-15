"""
Package documentation test :)
"""

from django.contrib.auth.models import User
from rest_framework.exceptions import ValidationError
from rest_framework.permissions import AllowAny
from rest_framework.views import APIView
from ..serializers.register import RegisterSerializer
from rest_framework.response import Response
from cronosv2.utils.custom_response import CustomResponse
from rest_framework import status


class RegisterAPIView(APIView):
    """
    """
    queryset = User.objects.all()
    permission_classes = [AllowAny]
    serializer_class = RegisterSerializer

    @staticmethod
    def save_new_basic_user(data: list):
        """
        Save a new user with basic information

        Args:
            data['username'] (str, unique): The username
            data['password'] (str): The user's password
            data['password2'] (str): Confirm the user's password
            data['email'] (str, unique): The user's email
            data['first_name'] (str): The user's real first name
            data['last_name'] (str): The user's real last name
            ...
            data['is_staff'] (bool, optional)

        Returns:
            obj
                The new user object

        Raises:
            AnyError: If anything bad happens.

        """
        serializer = RegisterSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return serializer.data
        else:
            raise ValidationError(serializer.errors)

    def post(self, request, format=None):
        """
        Create a new UserProfile item

        Args:
            request ():
            format (, optional):

        Returns:

        Raises:

        """
        new_user = self.save_new_basic_user(request.data)
        response = CustomResponse(data=new_user, status_code=status.HTTP_201_CREATED)
        return response.json()
