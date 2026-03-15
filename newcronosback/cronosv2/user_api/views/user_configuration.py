from rest_framework.exceptions import ValidationError
from rest_framework.response import Response
from cronosv2.utils.custom_response import CustomResponse
from rest_framework.views import APIView
from ..serializers.user_configuration import (UserConfigurationGetSerializer,
                                              UserConfigurationPostSerializer,
                                              UserConfigurationPutSerializer)
from rest_framework import status
from django.http import Http404
from rest_framework.permissions import IsAuthenticated
from ..models import UserConfiguration


class UserConfigurationAPIView(APIView):
    queryset = UserConfiguration.objects.all()
    permission_classes = [IsAuthenticated]

    @staticmethod
    def save_configuration(data: list):
        """
        Save user configuration

        Args:

        Returns:
            obj
                The new user configuration object

        Raises:
            AnyError: If anything bad happens.

        """
        serializer = UserConfigurationPostSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return serializer.data
        else:
            raise ValidationError(serializer.errors)

    def get(self, request, format=None, *args, **kwargs):
        """
        Gets all objects of this UserConfiguration model
        """
        user_configuration = UserConfiguration.objects.all()
        serializer = UserConfigurationGetSerializer(user_configuration, many=True)

        return Response(serializer.data)

    def post(self, request, format=None):
        """
        Create a new UserConfiguration item

        Args:
            request ():
            format (, optional):

        Returns:

        Raises:

        """
        user_configuration = self.save_configuration(request.data)
        response = CustomResponse(data=user_configuration, status_code=status.HTTP_201_CREATED)
        return response.json()


class UserConfigurationAPIViewDetail(APIView):
    """
    Class-based for api: Other CRUD actions
    """

    permission_classes = [IsAuthenticated]

    def get_object(self, pk):
        """
        Get an object with this pk
        """
        try:
            return UserConfiguration.objects.get(pk=pk)
        except UserConfiguration.DoesNotExist:
            raise Http404

    def get(self, request, pk, format=None):
        """
        Get data from the object with this pk
        """
        user_configuration = self.get_object(pk)
        serializer = UserConfigurationGetSerializer(user_configuration)

        return Response(serializer.data)

    def put(self, request, pk, format=None):
        """
        Update one UserConfiguration item
        """
        user_configuration = self.get_object(pk)
        serializer = UserConfigurationPutSerializer(user_configuration, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk, format=None):
        """
        Delete (softDelete) of this Useronfiguration item
        """
        user_configuration = self.get_object(pk)
        user_configuration.delete()

        return Response(status=status.HTTP_204_NO_CONTENT)
