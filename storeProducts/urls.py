from django.urls import path
from storeProducts.views import index, products, basket_add, basket_remove, profile, ProductCategory

app_name = 'storeProducts'

urlpatterns = [
    path('', index, name='main'),
    path('baskets/add/<int:product_id>/', basket_add, name='basket_add'),
    path('page/<int:page_number>/', products, name='paginator'),
    path('baskets/remove/<int:basket_id>/', basket_remove, name='basket_remove'),
    path('products/', products, name='products'),
    path('profile/', profile, name='profile'),
    path('category/<int:category_id>/', products, name='category'),
]
