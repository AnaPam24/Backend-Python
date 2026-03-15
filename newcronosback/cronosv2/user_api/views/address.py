from rest_framework.response import Response
from rest_framework.views import APIView
from ..serializers.address import AddressGetSerializer, AddressPostSerializer, AddressPutSerializer
from rest_framework import status
from django.http import Http404
from rest_framework.permissions import IsAuthenticated
from ..models import Address


class AddressAPIView(APIView):
    """
    Class-based for api: Generic GET and POST actions
    """

    permission_classes = [IsAuthenticated]

    def get(self, request, format=None, *args, **kwargs):
        """
        Gets all objects of this UserType model
        """
        address = Address.objects.all()
        serializer = AddressGetSerializer(address, many=True)

        return Response(serializer.data)

    def post(self, request, format=None):
        """
        Create a new UserType item
        """
        serializer = AddressPostSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class AddressAPIViewDetail(APIView):
    """
    Class-based for api: Other CRUD actions
    """

    permission_classes = [IsAuthenticated]

    def get_object(self, pk):
        """
        Get an object with this pk
        """
        try:
            return Address.objects.get(pk=pk)
        except Address.DoesNotExist:
            raise Http404

    def get(self, request, pk, format=None):
        """
        Get data from the object with this pk
        """
        address = self.get_object(pk)
        serializer = AddressGetSerializer(address)

        return Response(serializer.data)

    def put(self, request, pk, format=None):
        """
        Update one UserType item
        """
        address = self.get_object(pk)
        serializer = AddressPutSerializer(address, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk, format=None):
        """
        Delete (softDelete) of this UserType item
        """
        address = self.get_object(pk)
        address.delete()

        return Response(status=status.HTTP_204_NO_CONTENT)
