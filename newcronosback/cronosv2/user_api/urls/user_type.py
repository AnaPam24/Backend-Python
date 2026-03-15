from django.urls import path
from ..views.user_type import UserTypeAPIView, UserTypeAPIViewDetail

app_name = 'user_user_type'

urlpatterns = [
    # Get all user types [GET]
    path('user/v1/type', UserTypeAPIView.as_view(), name='user_type_get_all'),
    # Create new user type [POST]
    path('user/v1/type/', UserTypeAPIView.as_view(), name='user_type_post'),
    # Get a specific user type [GET]
    path('user/v1/type/<int:pk>/', UserTypeAPIViewDetail.as_view(), name='user_type_get'),
    # Update a specific user type [PUT]
    path('user/v1/type/<int:pk>/', UserTypeAPIViewDetail.as_view(), name='user_type_put'),
    # Delete a specific user type [DELETE]
    path('user/v1/type/<int:pk>/', UserTypeAPIViewDetail.as_view(), name='user_type_delete')
]
