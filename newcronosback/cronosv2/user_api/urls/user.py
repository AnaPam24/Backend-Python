from django.urls import path
from ..views.user import UserAPIView

app_name = 'user_user'

urlpatterns = [
    # Search user by username [GET]
    path('user/v1/me', UserAPIView.as_view(), name='user_all'),
]
