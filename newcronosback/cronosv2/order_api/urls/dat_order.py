from django.urls import path
from ..views.dat_order import DatOrderAPIView, DatOrderAPIViewDetail

app_name = 'cronos_order'

urlpatterns = [
    # Get all user profile [GET]
    path('order/v1/get', DatOrderAPIView.as_view(), name='dat_order_get_all'),
    # Create new user profile [POST]
    path('order/v1/post/', DatOrderAPIView.as_view(), name='dat_order_post'),
    # Get a specific user profile [GET]
    path('order/v1/get/<int:pk>/', DatOrderAPIViewDetail.as_view(), name='dat_order_get'),
    # Update a specific user profile [PUT]
    path('order/v1/put/<int:pk>/', DatOrderAPIViewDetail.as_view(), name='dat_order_put'),
    # Delete a specific user profile [DELETE]
    path('order/v1/delete/<int:pk>/', DatOrderAPIViewDetail.as_view(), name='dat_order_delete')
]
