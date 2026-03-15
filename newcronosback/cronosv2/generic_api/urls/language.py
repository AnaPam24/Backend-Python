from django.urls import path
from ..views.language import LanguageAPIView, LanguageAPIViewDetail

app_name = 'generic_language'

urlpatterns = [
    # Get all units [GET]
    path('generic/v1/language', LanguageAPIView.as_view(), name='language_get_all'),
    # Create new units [POST]
    path('generic/v1/language/', LanguageAPIView.as_view(), name='language_post'),
    # Get a specific units [GET]
    path('generic/v1/language/<int:pk>/', LanguageAPIViewDetail.as_view(), name='language_get'),
    # Update a specific units [PUT]
    path('generic/v1/language/<int:pk>/', LanguageAPIViewDetail.as_view(), name='language_put'),
    # Delete a specific units [DELETE]
    path('generic/v1/language/<int:pk>/', LanguageAPIViewDetail.as_view(), name='language_delete'),

]