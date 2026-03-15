from django.urls import path
from ..views.currency import CurrencyAPIView, CurrencyAPIViewDetail

app_name = 'generic_currency'

urlpatterns = [
    # Get all currencies [GET]
    path('generic/v1/currency', CurrencyAPIView.as_view(), name='currency_get_all'),
    # Create new currencies [POST]
    path('generic/v1/currency/', CurrencyAPIView.as_view(), name='currency_post'),
    # Get a specific currencies [GET]
    path('generic/v1/currency/<int:pk>/', CurrencyAPIViewDetail.as_view(), name='currency_get'),
    # Update a specific currencies [PUT]
    path('generic/v1/currency/<int:pk>/', CurrencyAPIViewDetail.as_view(), name='currency_put'),
    # Delete a specific currencies [DELETE]
    path('generic/v1/currency/<int:pk>/', CurrencyAPIViewDetail.as_view(), name='currency_delete')
]