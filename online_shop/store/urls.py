from django.urls import path, include
from rest_framework import routers

from .views import (
    UserProfileViewSet, CategoryListAPIView, CategoryDetailAPIView,
    SubCategoryListAPIView, SubCategoryDetailAPIView,
    ProductListAPIView, ProductDetailAPIView,
    ProductImageViewSet, ReviewViewSet,
    CartViewSet, CartItemViewSet, RegisterView, LogoutView, LoginView
)

router = routers.DefaultRouter()
router.register(r'user', UserProfileViewSet, basename='user')
router.register(r'product_image', ProductImageViewSet, basename='product_image')
router.register(r'review', ReviewViewSet, basename='review')
router.register(r'cart', CartViewSet, basename='cart')
router.register(r'cart_item', CartItemViewSet, basename='cart_item')

urlpatterns = [
    path('', include(router.urls)),
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),

    path('category/', CategoryListAPIView.as_view(), name='category_list'),
    path('category/<int:pk>/', CategoryDetailAPIView.as_view(), name='category_detail'),
    path('subcategory/', SubCategoryListAPIView.as_view(), name='subcategory_list'),
    path('subcategory/<int:pk>/', SubCategoryDetailAPIView.as_view(), name='subcategory_detail'),
    path('product/', ProductListAPIView.as_view(), name='product_list'),
    path('product/<int:pk>/', ProductDetailAPIView.as_view(), name='product_detail'),
]
