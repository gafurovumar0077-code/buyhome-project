from rest_framework.routers import DefaultRouter
from .views import *
from django.contrib import admin
from django.urls import path, include


urlpatterns = [
    path('admin/', admin.site.urls),
]
