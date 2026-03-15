"""
Package documentation test :)
"""
# from django.contrib.auth.models import User as UserModel

from cronosv2.utils.custom_response import CustomResponse
from django.contrib.auth.models import User
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView

from ..serializers.user import UserGetSerializer, UserInfoGetSerializer


class UserAPIView(APIView):
    """
    """
    queryset = User.objects.all()
    permission_classes = [IsAuthenticated]
    serializer_class = UserGetSerializer

    def get(self, request, format=None, *args, **kwargs):
        """
        Gets authenticated user info
        """
        user = request.user

        serializer = UserInfoGetSerializer(user, many=False)
        response = CustomResponse(data=serializer.data, status_code=status.HTTP_200_OK)
        return response.json()

