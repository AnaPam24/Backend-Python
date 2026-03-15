from django.urls import path
from ..views.user_profile import UserProfileAPIView, UserProfileAPIViewDetail

app_name = 'user_user_profile'

urlpatterns = [
    # Get all user profile [GET]
    path('user/v1/profile', UserProfileAPIView.as_view(), name='user_profile_get_all'),
    # Create new user profile [POST]
    path('user/v1/profile/', UserProfileAPIView.as_view(), name='user_profile_post'),
    # Get a specific user profile [GET]
    path('user/v1/profile/<int:pk>/', UserProfileAPIViewDetail.as_view(), name='user_profile_get'),
    # Update a specific user profile [PUT]
    path('user/v1/profile/<int:pk>/', UserProfileAPIViewDetail.as_view(), name='user_profile_put'),
    # Delete a specific user profile [DELETE]
    path('user/v1/profile/<int:pk>/', UserProfileAPIViewDetail.as_view(), name='user_profile_delete')
]