from django.urls import path
from ..views.product import (ProductAPIView,
                             ProductAPIViewDetail,
                             ProductAPIViewCategoryTree,
                             ProductAPIViewCategoryProducts)

app_name = 'generic_product'

urlpatterns = [
    # Get all user profile [GET]
    path('generic/v1/product', ProductAPIView.as_view(), name='product_get_all'),
    # Create new user profile [POST]
    path('generic/v1/product/', ProductAPIView.as_view(), name='product_post'),
    # Get a specific user profile [GET]
    path('generic/v1/product/<int:pk>/', ProductAPIViewDetail.as_view(), name='product_get'),
    # Update a specific user profile [PUT]
    path('generic/v1/product/<int:pk>/', ProductAPIViewDetail.as_view(), name='product_put'),
    # Delete a specific user profile [DELETE]
    path('generic/v1/product/<int:pk>/', ProductAPIViewDetail.as_view(), name='product_delete'),
    # Get category tree [GET]
    path('generic/v1/product/category-tree', ProductAPIViewCategoryTree.as_view(), name='product_get_category_tree'),
    # Get category products [GET]
    path('generic/v1/product/category/<int:pk>',
         ProductAPIViewCategoryProducts.as_view(),
         name='product_get_category_products')
]
