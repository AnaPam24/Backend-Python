from django.urls import path
from ...views.user.product import UserProductsAPIViewDetail, UserProductsWithCategoriesAPIViewDetail

app_name = 'quoter_user_products'

urlpatterns = [
    # Get user's products [GET]
    path('quoter/v1/user/<int:pk>/products', UserProductsAPIViewDetail.as_view(), name='quoter_user_products'),
    path('quoter/v1/user/<int:pk>/categories/products', UserProductsWithCategoriesAPIViewDetail.as_view(),
         name='quoter_user_products_with_categories'),
]
