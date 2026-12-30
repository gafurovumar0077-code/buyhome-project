from django.urls import path
from .views import *

urlpatterns = [
    path('register/', Register.as_view(), name='register'),
    path('login/', LOginApiview.as_view(), name='login'),
    path('refresh/', RefreshTokenApiView.as_view(), name='refresh'),
    path('logout/', LOgoutApiview.as_view(), name='logout'),
]