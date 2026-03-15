from django.urls import path
from ...views.mongo_db.user_validate import UserValidateAPIView

app_name = 'user_mongodb'

urlpatterns = [
    # Search user by username [POST]
    path('user/v1/validate', UserValidateAPIView.as_view(), name='user_validate'),
]
