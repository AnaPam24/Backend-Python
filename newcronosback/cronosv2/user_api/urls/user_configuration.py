from django.urls import path
from ..views.user_configuration import UserConfigurationAPIView, UserConfigurationAPIViewDetail

app_name = 'user_user_configuration'

urlpatterns = [
    # Get all user configuration [GET]
    path('user/v1/configuration', UserConfigurationAPIView.as_view(), name='user_configuration_get_all'),
    # Create new user configuration [POST]
    path('user/v1/configuration/', UserConfigurationAPIView.as_view(), name='user_configuration_post'),
    # Get a specific user configuration [GET]
    path('user/v1/configuration/<int:pk>/',
         UserConfigurationAPIViewDetail.as_view(),
         name='user_configuration_get'),
    # Update a specific user configuration [PUT]
    path('user/v1/configuration/<int:pk>/',
         UserConfigurationAPIViewDetail.as_view(),
         name='user_configuration_put'),
    # Delete a specific user configuration [DELETE]
    path('user/v1/configuration/<int:pk>/',
         UserConfigurationAPIViewDetail.as_view(),
         name='user_configuration_delete')
]
