from django.urls import path
from ..views.tmp_export_sae import TmpExportSaeAPIView, TmpExportSaeAPIViewDetail, TmpExportSaeOrdersArrAPIView

app_name = 'accountancy_tmp_export_sae'

urlpatterns = [
    # Get all tmp_export_sae [GET]
    path('accountancy/v1/tmp/export/sae', TmpExportSaeAPIView.as_view(), name='tmp_export_sae_get_all'),
    # Create tmp_export_sae row [POST]
    path('accountancy/v1/tmp/export/sae/', TmpExportSaeOrdersArrAPIView.as_view(), name='tmp_export_sae_post'),
    # Get a specific tmp_export_sae [GET]
    path('accountancy/v1/tmp/export/sae/<str:pk>/', TmpExportSaeAPIViewDetail.as_view(), name='tmp_export_sae_get'),
    # Update a specific user profile [PUT]
    path('accountancy/v1/tmp/export/sae/<str:pk>/', TmpExportSaeAPIViewDetail.as_view(), name='tmp_export_sae_put'),
    # Delete a specific user profile [DELETE]
    path('accountancy/v1/tmp/export/sae/<str:pk>/', TmpExportSaeAPIViewDetail.as_view(), name='tmp_export_sae_delete'),
    # Get selected orders and convert to arr [GET]
    path('accountancy/v1/tmp/export/sae/orders', TmpExportSaeOrdersArrAPIView.as_view(),
         name='tmp_export_sae_get_orders_arr')
]
