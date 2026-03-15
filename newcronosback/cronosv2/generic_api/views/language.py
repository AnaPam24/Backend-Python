from rest_framework.response import Response
from rest_framework.views import APIView
from ..serializers.language import LanguageGetSerializer, LanguagePostSerializer, LanguagePutSerializer
from rest_framework.permissions import IsAuthenticated
from ..models import Language
from cronosv2.utils.custom_response import CustomResponse
from rest_framework import status
from django.http import Http404
from rest_framework.exceptions import ValidationError


class LanguageAPIView(APIView):
    """
    Class-based for api: Generic GET and POST actions
    """

    permission_classes = [IsAuthenticated]

    @staticmethod
    def save_new_language(data: list):
        """
        Save a new user with basic information

        Args:

        Returns:
            obj
                The new user object

        Raises:
            AnyError: If anything bad happens.

        """
        serializer = LanguagePostSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return serializer.data
        else:
            raise ValidationError(serializer.errors)

    def get(self, request, format=None, *args, **kwargs):
        """
        Gets all objects of this UserType model

        Args:
            request:
            format:
            *args:
            **kwargs:

        Returns:

        Raises:

        """
        language = Language.objects.all()
        serializer = LanguageGetSerializer(language, many=True)
        response = CustomResponse(data=serializer.data, status_code=status.HTTP_200_OK)
        return response.json()

    def post(self, request, format=None):
        """
        Create a new UserType item

        Args:
            request ():
            format (, optional):

        Returns:

        Raises:

        """
        language = self.save_new_language(request.data)
        response = CustomResponse(data=language, status_code=status.HTTP_201_CREATED)
        return response.json()


class LanguageAPIViewDetail(APIView):
    """
    Class-based for api: Other CRUD actions
    """

    permission_classes = [IsAuthenticated]

    def get_object(self, pk):
        """
        Get an object with this pk
        """
        try:
            return Language.objects.get(pk=pk)
        except Language.DoesNotExist:
            raise Http404

    def get(self, request, pk, format=None):
        """
        Get data from the object with this pk
        """
        language = self.get_object(pk)
        serializer = LanguageGetSerializer(language)
        response = CustomResponse(data=serializer.data, status_code=status.HTTP_200_OK)
        return response.json()

    def put(self, request, pk, format=None):
        """
        Update one UserType item
        """
        language = self.get_object(pk)
        serializer = LanguagePutSerializer(language, data=request.data)
        if serializer.is_valid():
            serializer.save()
            response = CustomResponse(data=serializer.data, status_code=status.HTTP_200_OK)
        else:
            response = CustomResponse(data=serializer.errors, status_code=status.HTTP_304_NOT_MODIFIED)

        return response.json()

    def delete(self, request, pk, format=None):
        """
        Delete (softDelete) of this UserType item
        """
        language = self.get_object(pk)
        language.delete()
        response = CustomResponse(data=[], status_code=status.HTTP_204_NO_CONTENT)
        return response.json()
