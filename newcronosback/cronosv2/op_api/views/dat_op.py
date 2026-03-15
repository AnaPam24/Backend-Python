from rest_framework.response import Response
from rest_framework.views import APIView
from ..serializers.dat_op import DatOpGetSerializer
from rest_framework import status
from django.http import Http404
from rest_framework.permissions import IsAuthenticated
from ..models import DatOp
from cronosv2.utils.custom_response import CustomResponse


class DatOpAPIView(APIView):
    """
    Class-based for api: Generic GET and POST actions
    """

    permission_classes = [IsAuthenticated]

    def get(self, request, format=None, *args, **kwargs):
        """
        Gets all objects of this UserType model
        """
        op = DatOp.objects.all()

        serializer = DatOpGetSerializer(op, many=True)
        response = CustomResponse(data=serializer.data, status_code=status.HTTP_200_OK)
        return response.json()

    def post(self, request, format=None):
        """
        Create a new UserType item
        """
        serializer = DatOpGetSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class DatOpAPIViewDetail(APIView):
    """
    Class-based for api: Other CRUD actions
    """

    permission_classes = [IsAuthenticated]

    def get_object(self, pk):
        """
        Get an object with this pk
        """
        try:
            return DatOp.objects.get(pk=pk)
        except DatOp.DoesNotExist:
            raise Http404

    def get(self, request, pk, format=None):
        """
        Get data from the object with this pk
        """
        op = self.get_object(pk)
        serializer = DatOpGetSerializer(op)

        return Response(serializer.data)

    def put(self, request, pk, format=None):
        """
        Update one UserType item
        """
        op = self.get_object(pk)
        serializer = DatOpGetSerializer(op, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk, format=None):
        """
        Delete (softDelete) of this UserType item
        """
        op = self.get_object(pk)
        op.delete()

        return Response(status=status.HTTP_204_NO_CONTENT)
