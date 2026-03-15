from rest_framework.views import APIView
from ..serializers.product import (ProductGetSerializer,
                                   ProductPostSerializer,
                                   ProductPutSerializer,
                                   ProductGetCategoryTreeSerializer,
                                   ProductGetCategoryProductsSerializer)
from rest_framework.permissions import IsAuthenticated
from ..models import Product
from ..scripts.tree_manager import TreeManager
from ..scripts.raw_query_manager import RawQueryManager
from ..scripts.product_manager import ProductManager
from cronosv2.utils.custom_response import CustomResponse
from rest_framework import status
from django.http import Http404
from rest_framework.exceptions import ValidationError


class ProductAPIView(APIView):
    """
    Class-based for api: Generic GET and POST actions
    """

    permission_classes = [IsAuthenticated]

    @staticmethod
    def save_new_product(data: list):
        """
        Save a new user with basic information

        Args:

        Returns:
            obj
                The new user object

        Raises:
            AnyError: If anything bad happens.

        """
        serializer = ProductPostSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return serializer.data
        else:
            raise ValidationError(serializer.errors)

    def get(self, request, format=None, *args, **kwargs):
        """
        Gets all objects of this UserProfile model
        """
        product = Product.objects.all()
        serializer = ProductGetSerializer(product, many=True)
        response = CustomResponse(data=serializer.data, status_code=status.HTTP_200_OK)
        return response.json()

    def post(self, request, format=None):
        """
        Create a new UserProfile item
        """
        product = self.save_new_product(request.data)
        response = CustomResponse(data=product, status_code=status.HTTP_201_CREATED)
        return response.json()


class ProductAPIViewDetail(APIView):
    """
    Class-based for api: Other CRUD actions
    """

    permission_classes = [IsAuthenticated]

    def get_object(self, pk):
        """
        Get an object with this pk
        """
        try:
            return Product.objects.get(pk=pk)
        except Product.DoesNotExist:
            raise Http404

    def get(self, request, pk, format=None):
        """
        Get data from the object with this pk
        """
        product = self.get_object(pk)
        serializer = ProductGetSerializer(product)
        response = CustomResponse(data=serializer.data, status_code=status.HTTP_200_OK)
        return response.json()

    def put(self, request, pk, format=None):
        """
        Update one UserProfile item
        """
        product = self.get_object(pk)
        serializer = ProductPutSerializer(product, data=request.data)
        if serializer.is_valid():
            serializer.save()
            response = CustomResponse(data=serializer.data, status_code=status.HTTP_200_OK)
        else:
            response = CustomResponse(data=serializer.errors, status_code=status.HTTP_304_NOT_MODIFIED)

        return response.json()

    def delete(self, request, pk, format=None):
        """
        Delete (softDelete) of this UserProfile item
        """
        product = self.get_object(pk)
        product.delete()
        response = CustomResponse(data=[], status_code=status.HTTP_204_NO_CONTENT)
        return response.json()


class ProductAPIViewCategoryTree(APIView):
    """

    """
    permission_classes = [IsAuthenticated]

    def get(self, request, format=None, *args, **kwargs):
        """
        Count products from each category_product
        """
        serializer = ProductGetCategoryTreeSerializer(data=request.data)
        if serializer.is_valid():
            category_tree = TreeManager(model_name='ProductCategory', app_name='generic_api').category_tree_raw()

            if not category_tree:
                raise Http404('Not found')

            index_list = ['pk', 'counter']
            response = CustomResponse(data=RawQueryManager.raw_sql_query_result_with_names(category_tree, index_list),
                                      status=status.HTTP_200_OK)
        else:
            response = CustomResponse(data=serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        return response.json()


class ProductAPIViewCategoryProducts(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request, pk, format=None):
        """
        Get all products from category_product

        Args:
            request:
            pk:
            format:

        Returns:

        """
        serializer = ProductGetCategoryProductsSerializer(data=request.data)
        if serializer.is_valid():
            category_tree = ProductManager(category_id=pk).category_products_raw()

            if not category_tree:
                raise Http404('Not found')

            index_list = ['pk', 'name', 'description', 'category']
            response = CustomResponse(data=RawQueryManager.raw_sql_query_result_with_names(category_tree, index_list),
                                      status=status.HTTP_200_OK)
        else:
            response = CustomResponse(data=serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        return response.json()
