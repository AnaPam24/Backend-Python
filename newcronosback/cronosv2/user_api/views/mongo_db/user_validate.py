"""
Package documentation test :)
"""
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from ...serializers.mongo_db.user_validate import UserValidateGetSerializer
from ...serializers.mongo_db.cat_clients import CatClientsGetSerializer
from cronosv2.utils.custom_response import CustomResponse
from rest_framework import status
from ...models import CatClients
import hashlib
from django.http import Http404


class UserValidateAPIView(APIView):
    """
    """
    permission_classes = [IsAuthenticated]
    serializer_class = UserValidateGetSerializer

    @staticmethod
    def get_mongodb_user(username: str, password: str):
        """

        Returns:

        """
        try:
            user = CatClients.objects.get(usr=username, pwd=hashlib.md5(password.encode("UTF-8")).hexdigest())
        except CatClients.DoesNotExist:
            raise Http404

        if not user:
            return False

        return user

    def post(self, request, format=None, *args, **kwargs):
        """
        Gets authenticated user info
        """
        serializer = UserValidateGetSerializer(data=request.data, many=False)
        if serializer.is_valid():
            # Search user in mongoDB
            exists = UserValidateAPIView.get_mongodb_user(request.data['username'], request.data['password'])
            user_serializer = CatClientsGetSerializer(exists, many=False)
            if exists:
                response = CustomResponse(data=user_serializer.data, status_code=status.HTTP_200_OK)
            else:
                response = CustomResponse(data=user_serializer.errors, status_code=status.HTTP_404_NOT_FOUND)

        else:
            response = CustomResponse(data=serializer.errors, status_code=status.HTTP_400_BAD_REQUEST)

        return response.json()

