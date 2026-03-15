from rest_framework.response import Response
from rest_framework.views import APIView
from ..serializers import line as SerializersLine
from rest_framework.permissions import IsAuthenticated
from django.db import transaction
from ..models import Line
from ..scripts.tree_manager import TreeManager
from ..scripts.raw_query_manager import RawQueryManager
from cronosv2.utils.custom_response import CustomResponse
from rest_framework import status
from django.http import Http404
from rest_framework.exceptions import ValidationError


class LineAPIView(APIView):
    """
    Class-based for api: Generic GET and POST actions
    """

    permission_classes = [IsAuthenticated]

    @staticmethod
    @transaction.atomic
    def save_new_line(data: list):
        """
        Save a new user with basic information

        Args:

        Returns:
            obj
                The new user object

        Raises:
            AnyError: If anything bad happens.

        """
        # QueryDict is INMUTABLE but its copy doesn't
        request_data = data.copy()

        serializer = SerializersLine.LinePostSerializer(data=request_data)

        # User basic data
        with transaction.atomic():
            if serializer.is_valid():
                origin_node_name = request_data['origin_node_name']
                new_node_type = request_data['level']
                new_line_name = request_data['name']
                description = request_data['description']

                item = Line.objects.get(name=origin_node_name)

                if new_node_type == 0:
                    # New node as a brother
                    try:
                        TreeManager(model_name='Line', app_name='generic_api').add_brother_node(
                            item,
                            new_line_name,
                            description
                        )
                    except Exception as ex:
                        raise ValidationError(ex)
                else:
                    # New node as a child
                    try:
                        TreeManager(model_name='Line', app_name='generic_api').add_child_node(
                            item,
                            new_line_name,
                            description
                        )
                    except Exception as ex:
                        raise ValidationError(ex)
            else:
                raise ValidationError(serializer.errors)

        return serializer.data

    def get(self, request, format=None, *args, **kwargs):
        """
        Gets all objects of this Line model
        """
        line = Line.objects.all()
        serializer = SerializersLine.LineGetSerializer(line, many=True)
        response = CustomResponse(data=serializer.data, status_code=status.HTTP_200_OK)
        return response.json()

    def post(self, request, format=None):
        """
        Create a new Line item
        https://runebook.dev/es/docs/django/topics/db/transactions
        """
        line = self.save_new_line(request.data)
        response = CustomResponse(data=line, status_code=status.HTTP_201_CREATED)
        return response.json()


class LineAPIViewDetail(APIView):
    """
    Class-based for api: Other CRUD actions
    """

    permission_classes = [IsAuthenticated]

    @staticmethod
    def get_object(pk):
        """
        Get an object with this pk
        """
        try:
            return Line.objects.get(pk=pk)
        except Line.DoesNotExist:
            raise Http404

    def get(self, request, pk, format=None):
        """
        Get data from the object with this pk
        """
        line = self.get_object(pk)
        serializer = SerializersLine.LineGetSerializer(line)
        response = CustomResponse(data=serializer.data, status_code=status.HTTP_200_OK)
        return response.json()

    def put(self, request, pk, format=None):
        """
        Update one Line item
        """
        line = self.get_object(pk)
        serializer = SerializersLine.LinePutSerializer(line, data=request.data)
        if serializer.is_valid():
            serializer.save()
            response = CustomResponse(data=serializer.data, status_code=status.HTTP_200_OK)
        else:
            response = CustomResponse(data=serializer.errors, status_code=status.HTTP_304_NOT_MODIFIED)

        return response.json()

    def delete(self, request, pk, format=None):
        """
        Delete (softDelete) of this Line item
        """
        line = self.get_object(pk)
        line.delete()
        response = CustomResponse(data=[], status_code=status.HTTP_204_NO_CONTENT)
        return response.json()


class LineAPIViewFullTree(APIView):
    """

    """
    permission_classes = [IsAuthenticated]

    def get(self, request, format=None, *args, **kwargs):
        """
        Gets all objects of this Line model
        """
        serializer = SerializersLine.LineGetFullTreeSerializer(data=request.data)
        if serializer.is_valid():
            full_tree = TreeManager(
                model_name='Line',
                app_name='generic_api').full_tree_raw(
                request.data['parent_name'])

            if not full_tree:
                raise Http404('Not found')

            index_list = ['pk', 'name']
            response = CustomResponse(data=RawQueryManager.raw_sql_query_result_with_names(full_tree, index_list),
                                      status=status.HTTP_200_OK)
        else:
            response = CustomResponse(data=serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        return response.json()


class LineAPIViewTreeLeafNodes(APIView):
    """

    """
    permission_classes = [IsAuthenticated]

    def get(self, request, format=None, *args, **kwargs):
        """
        Gets all objects of this Line model
        """
        serializer = SerializersLine.LineGetTreeLeafNodesSerializer(data=request.data)
        if serializer.is_valid():
            leaf_nodes = TreeManager(model_name='Line', app_name='generic_api').all_leaf_nodes_raw()

            if not leaf_nodes:
                raise Http404('Not found')

            index_list = ['pk', 'name']
            response = CustomResponse(data=RawQueryManager.raw_sql_query_result_with_names(leaf_nodes, index_list),
                                      status=status.HTTP_200_OK)
        else:
            response = CustomResponse(data=serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        return response.json()


class LineAPIViewSinglePath(APIView):
    """

    """
    permission_classes = [IsAuthenticated]

    def get(self, request, format=None, *args, **kwargs):
        """
        Gets all objects of this Line model
        """
        serializer = SerializersLine.LineGetTreeSinglePathSerializer(data=request.data)
        if serializer.is_valid():
            single_path = TreeManager(
                model_name='Line',
                app_name='generic_api').single_path_raw(
                request.data['parent_name'])

            if not single_path:
                raise Http404('Not found')

            index_list = ['pk', 'name']
            response = CustomResponse(data=RawQueryManager.raw_sql_query_result_with_names(single_path, index_list),
                                      status=status.HTTP_200_OK)
        else:
            response = CustomResponse(data=serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        return response.json()


class LineAPITreeNodesDepth(APIView):
    """

    """
    permission_classes = [IsAuthenticated]

    def get(self, request, format=None, *args, **kwargs):
        """
        Gets all objects of this Line model
        """
        serializer = SerializersLine.LineGetTreeNodesDepthSerializer(data=request.data)
        if serializer.is_valid():
            nodes_depth = TreeManager(model_name='Line', app_name='generic_api').all_nodes_depth_raw()

            if not nodes_depth:
                raise Http404('Not found')

            index_list = ['pk', 'name', 'depth']
            response = CustomResponse(data=RawQueryManager.raw_sql_query_result_with_names(nodes_depth, index_list),
                                      status=status.HTTP_200_OK)
        else:
            response = CustomResponse(data=serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        return response.json()


class LineAPIViewSubtreeDepth(APIView):
    """

    """
    permission_classes = [IsAuthenticated]

    def get(self, request, format=None, *args, **kwargs):
        """
        Gets all objects of this Line model
        """
        serializer = SerializersLine.LineGetSubtreeDepthSerializer(data=request.data)
        if serializer.is_valid():
            nodes_depth = TreeManager(
                model_name='Line',
                app_name='generic_api').subtree_depth_raw(
                request.data['parent_name'])

            if not nodes_depth:
                raise Http404('Not found')

            index_list = ['name', 'depth']
            response = CustomResponse(data=RawQueryManager.raw_sql_query_result_with_names(nodes_depth, index_list),
                                      status=status.HTTP_200_OK)
        else:
            response = CustomResponse(data=serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        return response.json()
