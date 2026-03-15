from django.http import Http404
from rest_framework.exceptions import ValidationError
from rest_framework.response import Response
from cronosv2.utils.custom_response import CustomResponse
from rest_framework.views import APIView
from ...serializers.user.price_list import (UserPriceListGetSerializer,
                                            UserPriceListPostSerializer,
                                            UserPriceListDeleteSerializer)
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from ...models import PriceListUserProfiles
from user_api.models import UserProfile


class UserPriceListAPIView(APIView):
    """
    Class-based for api: Generic GET and POST actions
    """

    permission_classes = [IsAuthenticated]

    @staticmethod
    def save_new_user_price_list(data: list):
        """
        Save a new user with basic information

        Args:

        Returns:
            obj
                The new user object

        Raises:
            AnyError: If anything bad happens.

        """
        serializer = UserPriceListPostSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return serializer.data
        else:
            raise ValidationError(serializer.errors)

    def get(self, request, format=None, *args, **kwargs):
        """

        Args:
            request:
            format:
            *args:
            **kwargs:

        Returns:

        Raises:

        """
        serializer = UserPriceListGetSerializer(data=request.data)
        if serializer.is_valid():
            user_price_list = PriceListUserProfiles.objects.filter(user_profile_id=int(request.data['user_profile_id']))
            serializer = UserPriceListGetSerializer(user_price_list, many=True)
            response = CustomResponse(data=serializer.data, status_code=status.HTTP_201_CREATED)
            return response.json()
        else:
            raise ValidationError(serializer.errors)

    def post(self, request, format=None):
        """
        Create a new price list item

        Args:
            request ():
            format (, optional):

        Returns:

        Raises:

        """
        user_price_list = self.save_new_user_price_list(request.data)
        response = CustomResponse(data=user_price_list, status_code=status.HTTP_201_CREATED)
        return response.json()

    def delete(self, request,  format=None):
        """
        Delete (softDelete) of this UserType item
        """
        serializer = UserPriceListDeleteSerializer(data=request.data)
        if serializer.is_valid():
            user_price_list = PriceListUserProfiles.objects.filter(
                user_profile_id=int(request.data['user_profile_id']),
                price_list_id=int(request.data['price_list_id'])
            )
            serializer = UserPriceListDeleteSerializer(user_price_list, many=True)
            response = CustomResponse(data=serializer.data, status_code=status.HTTP_200_OK)
            user_price_list.delete()
            return response.json()
        else:
            raise ValidationError(serializer.errors)


class UserPriceListAPIViewDetail(APIView):
    """
    Class-based for api: Other CRUD actions
    """

    permission_classes = [IsAuthenticated]

    def get_object(self, pk):
        """
        Get an object with this pk
        """
        try:
            return PriceListUserProfiles.objects.get(pk=pk)
        except PriceListUserProfiles.DoesNotExist:
            raise Http404

    def delete(self, request, pk, format=None):
        """
        Delete (softDelete) of this UserType item
        """
        discount = self.get_object(pk)
        discount.delete()

        return Response(status=status.HTTP_204_NO_CONTENT)


class UserPriceListAllApiView(APIView):
    """

    """

    permission_classes = [IsAuthenticated]

    def get(self, request, pk, format=None):
        """
        Get all price list for one specific user profile
        """
        all_user_price_list = PriceListUserProfiles.objects.filter(user_profile_id=pk)
        serializer = UserPriceListGetSerializer(all_user_price_list, many=True)
        response = CustomResponse(data=serializer.data, status_code=status.HTTP_200_OK)

        return response.json()
