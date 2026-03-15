from rest_framework.exceptions import ValidationError
from rest_framework.response import Response
from cronosv2.utils.custom_response import CustomResponse
from rest_framework.views import APIView
from ..serializers.user_profile import (UserProfileGetSerializer,
                                        UserProfilePostSerializer,
                                        UserProfilePutSerializer)
from rest_framework import status
from django.http import Http404
from rest_framework.permissions import IsAuthenticated
from ..models import UserProfile


class UserProfileAPIView(APIView):
    """

    """

    queryset = UserProfile.objects.all()
    permission_classes = [IsAuthenticated]

    @staticmethod
    def save_user_profile(data: list):
        """
        Save a user profile

        Args:

        Returns:
            obj
                The new user profile object

        Raises:
            AnyError: If anything bad happens.

        """
        serializer = UserProfilePostSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return serializer.data
        else:
            raise ValidationError(serializer.errors)

    def get(self, request, format=None, *args, **kwargs):
        """
        Gets all objects of this UserProfile model
        """
        user_profile = UserProfile.objects.all()
        serializer = UserProfileGetSerializer(user_profile, many=True)

        return Response(serializer.data)

    def post(self, request, format=None):
        """
        Create a new UserProfile item

        Args:
            request ():
            format (, optional):

        Returns:

        Raises:

        """
        user_profile = self.save_user_profile(request.data)
        response = CustomResponse(data=user_profile, status_code=status.HTTP_201_CREATED)
        return response.json()


class UserProfileAPIViewDetail(APIView):
    """
    Class-based for api: Other CRUD actions
    """

    permission_classes = [IsAuthenticated]

    def get_object(self, pk):
        """
        Get an object with this pk
        """
        try:
            return UserProfile.objects.get(pk=pk)
        except UserProfile.DoesNotExist:
            raise Http404

    def get(self, request, pk, format=None):
        """
        Get data from the object with this pk
        """
        user_profile = self.get_object(pk)
        serializer = UserProfileGetSerializer(user_profile)

        return Response(serializer.data)

    def put(self, request, pk, format=None):
        """
        Update one UserProfile item
        """
        user_profile = self.get_object(pk)
        serializer = UserProfilePutSerializer(user_profile, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk, format=None):
        """
        Delete (softDelete) of this UserProfile item
        """
        user_profile = self.get_object(pk)
        user_profile.delete()

        return Response(status=status.HTTP_204_NO_CONTENT)
