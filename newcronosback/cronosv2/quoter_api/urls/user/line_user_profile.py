from django.urls import path
from ...views.user.line_user_profile import UserLinesAPIViewDetail

app_name = 'quoter_user_lines'

urlpatterns = [
    # Get user's lines [GET]
    path('quoter/v1/user/<int:pk>/lines', UserLinesAPIViewDetail.as_view(), name='quoter_user_lines')
]
