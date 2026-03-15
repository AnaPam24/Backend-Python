from django.urls import path
from ...views.user.new import NewQuoterUserAPIView

app_name = 'quoter_user_register'

urlpatterns = [
    # Create new currencies [POST]
    path('quoter/v1/user/register/', NewQuoterUserAPIView.as_view(), name='quoter_user_post')
]
