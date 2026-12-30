from django.shortcuts import render
from rest_framework.views import Request
from rest_framework.decorators import APIView
from .serializers import *
from .models import *
from rest_framework import viewsets
from rest_framework import generics
# Create your views here.

class CrateCategoryAPIView(generics.CreateAPIView):
    serializer_class = CategorySerializer
    object = Category.objects.all()
class UpdateCategoryAPIView(generics.UpdateAPIView):
    serializer_class = CategorySerializer
    object = Category.objects.all()
class ShowCategoryAPIView(generics.ListAPIView):
    serializer_class = CategorySerializer
    object = Category.objects.all()
class DeleteCategoryAPIView(generics.DestroyAPIView):
    serializer_class = CategorySerializer
    object = Category.objects.all()