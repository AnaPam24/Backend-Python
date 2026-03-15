from django.urls import path
from ..views.address import AddressAPIView, AddressAPIViewDetail

app_name = 'user_address'

urlpatterns = [
    # Get all user types [GET]
    path('user/v1/address', AddressAPIView.as_view(), name='address_get_all'),
    # Create new user type [POST]
    path('user/v1/address/', AddressAPIView.as_view(), name='address_post'),
    # Get a specific user type [GET]
    path('user/v1/address/<int:pk>/', AddressAPIViewDetail.as_view(), name='address_get'),
    # Update a specific user type [PUT]
    path('user/v1/address/<int:pk>/', AddressAPIViewDetail.as_view(), name='address_put'),
    # Delete a specific user type [DELETE]
    path('user/v1/address/<int:pk>/', AddressAPIViewDetail.as_view(), name='address_delete')
]
