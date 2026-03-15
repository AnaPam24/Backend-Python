from django.urls import path
from ..views.product_category import (ProductCategoryAPIView,
                                      ProductCategoryAPIViewDetail,
                                      ProductCategoryAPIViewFullTree,
                                      ProductCategoryAPIViewTreeLeafNodes,
                                      ProductCategoryAPIViewSinglePath,
                                      ProductCategoryAPITreeNodesDepth,
                                      ProductCategoryAPIViewSubtreeDepth)

app_name = 'generic_product_category'

urlpatterns = [
    # Get all user types [GET]
    path('generic/v1/product-category', ProductCategoryAPIView.as_view(), name='product_category_get_all'),
    # Create new user type [POST]
    path('generic/v1/product-category/', ProductCategoryAPIView.as_view(), name='product_category_post'),
    # Get a specific user type [GET]
    path('generic/v1/product-category/<int:pk>/', ProductCategoryAPIViewDetail.as_view(), name='product_category_get'),
    # Update a specific user type [PUT]
    path('generic/v1/product-category/<int:pk>/', ProductCategoryAPIViewDetail.as_view(), name='product_category_put'),
    # Delete a specific user type [DELETE]
    path('generic/v1/product-category/<int:pk>/', ProductCategoryAPIViewDetail.as_view(), name='product_category_delete'),
    # Get full tree [GET]
    path('generic/v1/product-category/full-tree',
         ProductCategoryAPIViewFullTree.as_view(),
         name='product_category_get_full_tree'),
    # Get all leaf tree nodes [GET]
    path('generic/v1/product-category/tree-leaf-nodes',
         ProductCategoryAPIViewTreeLeafNodes.as_view(),
         name='product_category_get_tree_all_leaf_nodes'),
    # Get node single path [GET]
    path('generic/v1/product-category/node-single-path',
         ProductCategoryAPIViewSinglePath.as_view(),
         name='product_category_get_node_single_path'),
    # Get all nodes' depth [GET]
    path('generic/v1/product-category/all-nodes-depth',
         ProductCategoryAPITreeNodesDepth.as_view(),
         name='product_category_get_all_nodes_depth'),
    # Get all subtree nodes' depth [GET]
    path('generic/v1/product-category/subtree-all-nodes-depth',
         ProductCategoryAPIViewSubtreeDepth.as_view(),
         name='product_category_get_subtree_all_nodes_depth')
]
