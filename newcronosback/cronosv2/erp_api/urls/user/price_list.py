from django.urls import path
from ...views.user.price_list import UserPriceListAPIView, UserPriceListAPIViewDetail, UserPriceListAllApiView

app_name = 'erp_user_assign_price_list'

urlpatterns = [
    # Create new user price list [POST]
    path('erp/v1/user/price-list/', UserPriceListAPIView.as_view(), name='user_price_list_post'),
    # Get all user price list [GET]
    path('erp/v1/user/price-list/', UserPriceListAPIView.as_view(), name='user_price_list_get'),
    # Get all ONE user price lists [GET]
    path('erp/v1/user/<int:pk>/price-list/', UserPriceListAllApiView.as_view(), name='user_price_list_get_All'),
    # Delete a specific user price list [DELETE]
    path('erp/v1/user/price-list/', UserPriceListAPIViewDetail.as_view(), name='user_price_list_delete')
]
