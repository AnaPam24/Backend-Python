from django.urls import path
from ..views.price_list import PriceListAPIView, PriceListAPIViewDetail

app_name = 'erp_price_list'

urlpatterns = [
    # Get all currencies [GET]
    path('erp/v1/price-list', PriceListAPIView.as_view(), name='price_list_get_all'),
    # Create new price-list [POST]
    path('erp/v1/price-list/', PriceListAPIView.as_view(), name='price_list_post'),
    # Get a specific price-list [GET]
    path('erp/v1/price-list/<int:pk>/', PriceListAPIViewDetail.as_view(), name='price_list_get'),
    # Update a specific price-list [PUT]
    path('erp/v1/price-list/<int:pk>/', PriceListAPIViewDetail.as_view(), name='price_list_put'),
    # Delete a specific price-list [DELETE]
    path('erp/v1/price-list/<int:pk>/', PriceListAPIViewDetail.as_view(), name='price_list_delete')
]
