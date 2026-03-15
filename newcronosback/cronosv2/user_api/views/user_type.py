from rest_framework.response import Response
from rest_framework.views import APIView
from ..serializers.user_type import UserTypeGetSerializer, UserTypePostSerializer, UserTypePutSerializer
from rest_framework import status
from django.http import Http404
from rest_framework.permissions import IsAuthenticated
from ..models import UserType


class UserTypeAPIView(APIView):
    """
    Class-based for api: Generic GET and POST actions
    """

    permission_classes = [IsAuthenticated]

    def get(self, request, format=None, *args, **kwargs):
        """
        Gets all objects of this UserType model
        """
        # user_type = UserType.objects.all()
        # serializer = UserTypeGetSerializer(user_type, many=True)
        #
        # return Response(serializer.data)
        from accountancy_api.scripts.aspel_sae_query import AspelSaeQuery
        from cronosv2.utils.custom_response import CustomResponse

        query_class = AspelSaeQuery()
        result = query_class.all_my_clients()
        response = CustomResponse(data=result, status_code=status.HTTP_201_CREATED)
        return response.json()

    def post(self, request, format=None):
        """
        Create a new UserType item
        """
        serializer = UserTypePostSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class UserTypeAPIViewDetail(APIView):
    """
    Class-based for api: Other CRUD actions
    """

    permission_classes = [IsAuthenticated]

    def get_object(self, pk):
        """
        Get an object with this pk
        """
        try:
            return UserType.objects.get(pk=pk)
        except UserType.DoesNotExist:
            raise Http404

    def get(self, request, pk, format=None):
        """
        Get data from the object with this pk
        """
        user_type = self.get_object(pk)
        serializer = UserTypeGetSerializer(user_type)

        return Response(serializer.data)

    def put(self, request, pk, format=None):
        """
        Update one UserType item
        """
        user_type = self.get_object(pk)
        serializer = UserTypePutSerializer(user_type, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk, format=None):
        """
        Delete (softDelete) of this UserType item
        """
        user_type = self.get_object(pk)
        user_type.delete()

        return Response(status=status.HTTP_204_NO_CONTENT)
