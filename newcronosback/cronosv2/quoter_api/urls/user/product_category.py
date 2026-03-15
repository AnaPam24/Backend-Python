from django.urls import path
from ...views.user.product_category import UserProductCategoriesAPIViewDetail

app_name = 'quoter_user_product_categories'

urlpatterns = [
    path('quoter/v1/user/<int:pk>/product/categories', UserProductCategoriesAPIViewDetail.as_view(),
         name='quoter_user_categories')
]
