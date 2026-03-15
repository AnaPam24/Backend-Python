from rest_framework.response import Response
from rest_framework.views import APIView
from ..serializers.unit import UnitGetSerializer, UnitPostSerializer, UnitPutSerializer
from rest_framework.permissions import IsAuthenticated
from ..models import Unit
from cronosv2.utils.custom_response import CustomResponse
from rest_framework import status
from django.http import Http404
from rest_framework.exceptions import ValidationError


class UnitAPIView(APIView):
    """
    Class-based for api: Generic GET and POST actions
    """

    permission_classes = [IsAuthenticated]

    @staticmethod
    def save_new_unit(data: list):
        """
        Save a new user with basic information

        Args:

        Returns:
            obj
                The new user object

        Raises:
            AnyError: If anything bad happens.

        """
        serializer = UnitPostSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return serializer.data
        else:
            raise ValidationError(serializer.errors)

    def get(self, request, format=None, *args, **kwargs):
        """
        Gets all objects of this UserType model
        """
        unit = Unit.objects.all()
        serializer = UnitGetSerializer(unit, many=True)
        response = CustomResponse(data=serializer.data, status_code=status.HTTP_200_OK)
        return response.json()

    def post(self, request, format=None):
        """
        Create a new price list item

        Args:
            request ():
            format (, optional):

        Returns:

        Raises:

        """
        currency = self.save_new_unit(request.data)
        response = CustomResponse(data=currency, status_code=status.HTTP_201_CREATED)
        return response.json()


class UnitAPIViewDetail(APIView):
    """
    Class-based for api: Other CRUD actions
    """

    permission_classes = [IsAuthenticated]

    def get_object(self, pk):
        """
        Get an object with this pk
        """
        try:
            return Unit.objects.get(pk=pk)
        except Unit.DoesNotExist:
            raise Http404

    def get(self, request, pk, format=None):
        """
        Get data from the object with this pk
        """
        unit = self.get_object(pk)
        serializer = UnitGetSerializer(unit)
        response = CustomResponse(data=serializer.data, status_code=status.HTTP_200_OK)
        return response.json()

    def put(self, request, pk, format=None):
        """
        Update one UserType item
        """
        unit = self.get_object(pk)
        serializer = UnitPutSerializer(unit, data=request.data)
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
        unit = self.get_object(pk)
        unit.delete()
        response = CustomResponse(data=[], status_code=status.HTTP_204_NO_CONTENT)
        return response.json()
