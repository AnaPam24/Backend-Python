from rest_framework.exceptions import ValidationError
from rest_framework.response import Response
from rest_framework.views import APIView
from ..serializers.price_list import PriceListGetSerializer, PriceListPostSerializer, PriceListPutSerializer
from rest_framework import status
from django.http import Http404
from rest_framework.permissions import IsAuthenticated
from ..models import PriceList
from cronosv2.utils.custom_response import CustomResponse
from rest_framework import status


class PriceListAPIView(APIView):
    """
    Class-based for api: Generic GET and POST actions
    """

    permission_classes = [IsAuthenticated]

    @staticmethod
    def save_new_price_list(data: list):
        """
        Save a new user with basic information

        Args:

        Returns:
            obj
                The new user object

        Raises:
            AnyError: If anything bad happens.

        """
        serializer = PriceListPostSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return serializer.data
        else:
            raise ValidationError(serializer.errors)

    def get(self, request, format=None, *args, **kwargs):
        """
        Gets all objects of this UserType model
        """
        price_list = PriceList.objects.all()
        serializer = PriceListGetSerializer(price_list, many=True)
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
        price_list = self.save_new_price_list(request.data)
        response = CustomResponse(data=price_list, status_code=status.HTTP_201_CREATED)
        return response.json()


class PriceListAPIViewDetail(APIView):
    """
    Class-based for api: Other CRUD actions
    """

    permission_classes = [IsAuthenticated]

    def get_object(self, pk):
        """
        Get an object with this pk
        """
        try:
            return PriceList.objects.get(pk=pk)
        except PriceList.DoesNotExist:
            raise Http404

    def get(self, request, pk, format=None):
        """
        Get data from the object with this pk
        """
        price_list = self.get_object(pk)
        serializer = PriceListGetSerializer(price_list)
        response = CustomResponse(data=serializer.data, status_code=status.HTTP_200_OK)
        return response.json()

    def put(self, request, pk, format=None):
        """
        Update one UserType item
        """
        price_list = self.get_object(pk)
        serializer = PriceListPutSerializer(price_list, data=request.data)
        if serializer.is_valid():
            serializer.save()
            response = CustomResponse(data=serializer.data, status_code=status.HTTP_200_OK)
        else:
            response = CustomResponse(data=serializer.errors, status_code=status.HTTP_400_BAD_REQUEST)

        return response.json()

    def delete(self, request, pk, format=None):
        """
        Delete (softDelete) of this UserType item
        """
        price_list = self.get_object(pk)
        price_list.delete()

        return CustomResponse(data=[], status_code=status.HTTP_200_OK).json()
