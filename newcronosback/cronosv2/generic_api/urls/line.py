from django.urls import path
from ..views.line import (LineAPIView,
                          LineAPIViewDetail,
                          LineAPIViewFullTree,
                          LineAPIViewTreeLeafNodes,
                          LineAPIViewSinglePath,
                          LineAPITreeNodesDepth,
                          LineAPIViewSubtreeDepth)

app_name = 'generic_line'

urlpatterns = [
    # Get all user types [GET]
    path('generic/v1/line', LineAPIView.as_view(), name='line_get_all'),
    # Create new user type [POST]
    path('generic/v1/line/', LineAPIView.as_view(), name='line_post'),
    # Get a specific user type [GET]
    path('generic/v1/line/<int:pk>/', LineAPIViewDetail.as_view(), name='line_get'),
    # Update a specific user type [PUT]
    path('generic/v1/line/<int:pk>/', LineAPIViewDetail.as_view(), name='line_put'),
    # Delete a specific user type [DELETE]
    path('generic/v1/line/<int:pk>/', LineAPIViewDetail.as_view(), name='line_delete'),
    # Get full tree [GET]
    path('generic/v1/line/full-tree', LineAPIViewFullTree.as_view(), name='line_get_full_tree'),
    # Get all leaf tree nodes [GET]
    path('generic/v1/line/tree-leaf-nodes', LineAPIViewTreeLeafNodes.as_view(), name='line_get_tree_all_leaf_nodes'),
    # Get node single path [GET]
    path('generic/v1/line/node-single-path', LineAPIViewSinglePath.as_view(), name='line_get_node_single_path'),
    # Get all nodes' depth [GET]
    path('generic/v1/line/all-nodes-depth', LineAPITreeNodesDepth.as_view(), name='line_get_all_nodes_depth'),
    # Get all subtree nodes' depth [GET]
    path('generic/v1/line/subtree-all-nodes-depth', LineAPIViewSubtreeDepth.as_view(), name='line_get_subtree_all_nodes_depth')
]