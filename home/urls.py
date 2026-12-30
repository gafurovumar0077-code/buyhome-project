from rest_framework.routers import DefaultRouter
from .views import *
from django.contrib import admin
from django.urls import path, include
router = DefaultRouter()
router.register('properties', PropertyAPIView, basename='property')


urlpatterns = [
    path("category_create/", CrateCategoryAPIView.as_view(), name="create category"),
    path("show_category/", ShowCategoryAPIView.as_view(), name="show category"),
    path("update_category/<int:pk>", UpdateCategoryAPIView.as_view(), name="update category"),
    path("delete_category/<int:pk>", DeleteCategoryAPIView.as_view(), name="delete category"),
    path("", include(router.urls))
]
