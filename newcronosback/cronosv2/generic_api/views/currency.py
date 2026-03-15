from rest_framework.views import APIView
from ..serializers.currency import CurrencyGetSerializer, CurrencyPostSerializer, CurrencyPutSerializer
from rest_framework.permissions import IsAuthenticated
from ..models import Currency
from cronosv2.utils.custom_response import CustomResponse
from rest_framework import status
from django.http import Http404
from rest_framework.exceptions import ValidationError


class CurrencyAPIView(APIView):
    """
    Class-based for api: Generic GET and POST actions
    """

    permission_classes = [IsAuthenticated]

    @staticmethod
    def save_new_currency(data: list):
        """
        Save a new user with basic information

        Args:

        Returns:
            obj
                The new user object

        Raises:
            AnyError: If anything bad happens.

        """
        serializer = CurrencyPostSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return serializer.data
        else:
            raise ValidationError(serializer.errors)

    def get(self, request, format=None, *args, **kwargs):
        """
        Get all entries of currency model

        Args:
            request:
            format:
            *args:
            **kwargs:

        Returns:

        Raises:

        """
        currency = Currency.objects.all()
        serializer = CurrencyGetSerializer(currency, many=True)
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
        currency = self.save_new_currency(request.data)
        response = CustomResponse(data=currency, status_code=status.HTTP_201_CREATED)
        return response.json()


class CurrencyAPIViewDetail(APIView):
    """
    Class-based for api: Other CRUD actions
    """

    permission_classes = [IsAuthenticated]

    def get_object(self, pk):
        """
        Get an object with this pk
        """
        try:
            return Currency.objects.get(pk=pk)
        except Currency.DoesNotExist:
            raise Http404

    def get(self, request, pk, format=None):
        """
        Get data from the object with this pk
        """
        currency = self.get_object(pk)
        serializer = CurrencyGetSerializer(currency)
        response = CustomResponse(data=serializer.data, status_code=status.HTTP_200_OK)
        return response.json()

    def put(self, request, pk, format=None):
        """
        Update one UserType item
        """
        currency = self.get_object(pk)
        serializer = CurrencyPutSerializer(currency, data=request.data)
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
        currency = self.get_object(pk)
        currency.delete()
        response = CustomResponse(data=[], status_code=status.HTTP_204_NO_CONTENT)
        return response.json()
