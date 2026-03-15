from django.urls import path
from ..views.dat_op import DatOpAPIView, DatOpAPIViewDetail

app_name = 'cronos_op'

urlpatterns = [
    # Get all user profile [GET]
    path('op/v1/get', DatOpAPIView.as_view(), name='dat_op_get_all'),
    # Create new user profile [POST]
    path('op/v1/post/', DatOpAPIView.as_view(), name='dat_op_post'),
    # Get a specific user profile [GET]
    path('op/v1/get/<int:pk>/', DatOpAPIViewDetail.as_view(), name='dat_op_get'),
    # Update a specific user profile [PUT]
    path('op/v1/put/<int:pk>/', DatOpAPIViewDetail.as_view(), name='dat_op_put'),
    # Delete a specific user profile [DELETE]
    path('op/v1/delete/<int:pk>/', DatOpAPIViewDetail.as_view(), name='dat_op_delete')
]
