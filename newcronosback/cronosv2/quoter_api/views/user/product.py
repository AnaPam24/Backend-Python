from drf_yasg import openapi
from drf_yasg.utils import swagger_auto_schema
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from cronosv2.utils.custom_response import CustomResponse
from rest_framework import status
from rest_framework.exceptions import ValidationError
from ...serializers.user.product import QuoterUserProductsGetSerializer
from .product_category import UserProductCategoriesAPIViewDetail
from .line_user_profile import UserLinesAPIViewDetail
from generic_api.models import Product, ProductCategory
from generic_api.scripts.tree_manager import TreeManager


class UserProductsAPIViewDetail(APIView):
    permission_classes = [IsAuthenticated]

    @staticmethod
    def get_user_products(data: list):
        """
        Save a new user with basic information

        Args:

        Returns:
            obj
                The new user object

        Raises:
            AnyError: If anything bad happens.

        """
        result = {}
        serializer = QuoterUserProductsGetSerializer(data=data)
        if serializer.is_valid():
            # User product CATEGORIES!!
            user_categories = UserProductCategoriesAPIViewDetail.get_user_product_categories(data)
            for line, category in user_categories.items():
                category_products = []
                for category_name, category_id in category.items():
                    products = Product.objects.filter(category_id=category_id)
                    for product in products:
                        category_products.append((product.name, product.id), )

                    result.update({line: dict(category_products)})

            return result
        else:
            raise ValidationError(serializer.errors)

    @swagger_auto_schema(
        responses={200: 'Success', 409: 'Conflict', 400: 'Bad Request', 500: 'Internal Error Server'},
        manual_parameters=[openapi.Parameter('id', in_=openapi.IN_QUERY, type=openapi.TYPE_INTEGER)]
    )
    def get(self, request, pk, format=None):
        """Get all user products

        Args:
            request: A ``dict`` with the following keys:
                'user_id': ``int``: Internal user id,
                'profile_id': ``int``: Internal user profile id

        Returns:
            response: ``json``: A ``dict`` with the following keys
                'status': ``bool``: description,
                'code': ``int``: Response Code,
                'message': ``str``: Response message,
                'error_type': ``str``:: Error type (if exists),
                'errors': ``list``: Error list (if exists),
                'data': ``list``: List of created models

        Raises:
            ValidationError: Empty required attributes or already exists this register
            Http404: Some related model not found
            PermissionDenied: Denied access this endpoint
            NotAuthenticated: Need token for this request

        Notes:
            https://ribokit.github.io/docs/text/

        """
        request_data = request.data.copy()
        request_data['user_profile_id'] = pk

        result = self.get_user_products(request_data)
        return CustomResponse(data=result, status=status.HTTP_200_OK).json()


class UserProductsWithCategoriesAPIViewDetail(APIView):

    # Default permissions
    permission_classes = [IsAuthenticated]

    @staticmethod
    def get_category_products(name: str, line_id: int):
        """

        Args:
            name:
            line_id:

        Returns:

        """
        category = ProductCategory.objects.get(name=name, line_id=line_id)
        return Product.objects.filter(category_id=category.id).order_by('name')

    @staticmethod
    def assign_leaf_category_products(obj: dict, line_id: int, key: str):
        """

        Args:
            obj:
            lines:
            line_id:
            key:

        Returns:

        """
        category_products = UserProductsWithCategoriesAPIViewDetail.get_category_products(key, line_id)
        for product in category_products:
            obj[key].update({product.name: product.id})

        return obj

    @staticmethod
    def assign_category_products(obj: dict, line_id: int, key: str, new: str):
        """

        Args:
            obj:
            lines:
            line_id:
            key:
            new:

        Returns:

        """
        category_products = UserProductsWithCategoriesAPIViewDetail.get_category_products(new, line_id)
        for product in category_products:
            obj[key][new].update({product.name: product.id})

        return obj

    @staticmethod
    def find_item(obj: dict, key: str, new: str, lines: dict, actual_line_id: int):
        """
        Search a key in dict
        Args:
            obj: A ``dict`` width the final result
            key: ``str`` The parent nested name
            new: ``str`` The new child nested name
            lines: ``dict`` Lines with its pks
            actual_line_id: ``int`` The line id to relacionate this item

        Returns:
            A ``dict`` width the final result

        Raises:
            ValidationError: Empty required attributes or already exists this register
            Http404: Some related model not found
            PermissionDenied: Denied access this endpoint
            NotAuthenticated: Need token for this request

        """
        if key in obj:
            # Create an empty category item
            obj[key].update({new: {}})

            # Add products to this leaf category
            if key not in lines.keys():
                UserProductsWithCategoriesAPIViewDetail.assign_leaf_category_products(obj, actual_line_id, key)

            # Add products to this child category
            if new not in lines.keys():
                UserProductsWithCategoriesAPIViewDetail.assign_category_products(obj, actual_line_id, key, new)

            return obj

        for k, v in obj.items():
            if isinstance(v, dict):
                item = UserProductsWithCategoriesAPIViewDetail.find_item(v, key, new, lines, actual_line_id)
                if item is not None:
                    return obj

    @staticmethod
    def get_final_category_paths(categories_nested_path: list,
                                 line: str,
                                 final: dict,
                                 lines: dict,
                                 actual_line_id: int):
        """
        Create category/product final tree
        Args:
            categories_nested_path:
            line:
            final:
            lines:
            actual_line_id:

        Returns:

        """
        keys_list = [category.name for category in categories_nested_path if category.name.lower().find('root') == -1]

        category_index = 0
        for category in categories_nested_path:
            if category.name.lower().find('root') != -1:
                continue

            try:
                category_index += 1

                final[line] = UserProductsWithCategoriesAPIViewDetail.find_item(final[line], category.name,
                                                                                keys_list[category_index],
                                                                                lines, actual_line_id)
            except Exception:
                pass

        return final

    @staticmethod
    def get_user_products(data: list):
        """
        Save a new user with basic information

        Args:

        Returns:
            obj
                The new user object

        Raises:
            AnyError: If anything bad happens.

        """

        # Init basic resutl var
        result = {}

        # User lines
        user_lines = UserLinesAPIViewDetail.get_lines(data)

        # Initial tree with lines and categories level 1
        for line_name in user_lines:
            result[line_name] = {}

            all_nodes_depth = TreeManager(model_name='ProductCategory', app_name='generic_api').all_nodes_depth_raw(
                line_id=user_lines[line_name])

            # Get max node depth for parent categories
            node_init_depth = 0
            for node in all_nodes_depth:
                node_init_depth = node.depth
                break

            # Get only nodes with minus or equal depth
            for node in all_nodes_depth:
                if node.depth <= node_init_depth:
                    result[line_name][node.name] = {}

        serializer = QuoterUserProductsGetSerializer(data=data)
        if serializer.is_valid():
            # Get all user's categories
            user_categories = UserProductCategoriesAPIViewDetail.get_user_product_categories(data)

            # Create final structure with lines, categories and products BY USER LINE
            for line_name, line_category in user_categories.items():
                for category_name, category_id in line_category.items():
                    categories_nested_path = TreeManager(model_name='ProductCategory',
                                                         app_name='generic_api').single_path_raw(
                        parent_name=category_name,
                        line_id=user_lines[line_name])

                    result = UserProductsWithCategoriesAPIViewDetail.get_final_category_paths(categories_nested_path,
                                                                                              line_name,
                                                                                              result,
                                                                                              user_lines,
                                                                                              user_lines[line_name])

            return result
        else:
            raise ValidationError(serializer.errors)

    @swagger_auto_schema(
        responses={200: 'Success', 409: 'Conflict', 400: 'Bad Request', 500: 'Internal Error Server'},
        manual_parameters=[openapi.Parameter('id', in_=openapi.IN_QUERY, type=openapi.TYPE_INTEGER)]
    )
    def get(self, request, pk, format=None):
        """Get all user products

        Args:
            request: A ``dict`` with the following keys:
                'user_id': ``int``: Internal user id,
                'profile_id': ``int``: Internal user profile id

        Returns:
            response: ``json``: A ``dict`` with the following keys
                'status': ``bool``: description,
                'code': ``int``: Response Code,
                'message': ``str``: Response message,
                'error_type': ``str``:: Error type (if exists),
                'errors': ``list``: Error list (if exists),
                'data': ``list``: List of created models

        Raises:
            ValidationError: Empty required attributes or already exists this register
            Http404: Some related model not found
            PermissionDenied: Denied access this endpoint
            NotAuthenticated: Need token for this request

        Notes:
            https://ribokit.github.io/docs/text/

        """
        request_data = request.data.copy()
        request_data['user_profile_id'] = pk

        result = self.get_user_products(request_data)
        return CustomResponse(data=result, status=status.HTTP_200_OK).json()
