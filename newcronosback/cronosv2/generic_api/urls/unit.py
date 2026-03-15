from django.urls import path
from ..views.unit import UnitAPIView, UnitAPIViewDetail

app_name = 'generic_unit'

urlpatterns = [
    # Get all units [GET]
    path('generic/v1/unit', UnitAPIView.as_view(), name='unit_get_all'),
    # Create new units [POST]
    path('generic/v1/unit/', UnitAPIView.as_view(), name='unit_post'),
    # Get a specific units [GET]
    path('generic/v1/unit/<int:pk>/', UnitAPIViewDetail.as_view(), name='unit_get'),
    # Update a specific units [PUT]
    path('generic/v1/unit/<int:pk>/', UnitAPIViewDetail.as_view(), name='unit_put'),
    # Delete a specific units [DELETE]
    path('generic/v1/unit/<int:pk>/', UnitAPIViewDetail.as_view(), name='unit_delete')
]