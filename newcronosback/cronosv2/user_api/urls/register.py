from django.urls import path
from ..views.register import RegisterAPIView

app_name = 'user_user_registration'

urlpatterns = [
    # Create new user type [POST]
    path('user/v1/register/', RegisterAPIView.as_view(), name='new_user_post')
]
