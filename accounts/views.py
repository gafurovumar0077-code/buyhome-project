from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.serializers import TokenRefreshSerializer
from .models import CustomUser
# Create your views here.


class Register(APIView):
    def post(self, request):
        username = request.data.get("username")
        password = request.data.get("password")
        password2 = request.data.get("password2")
        if not username or not password or not password2:
            return Response({"message": "All fields are required"}, status=status.HTTP_400_BAD_REQUEST)
        if password != password2:
            return Response({"message": "Passwords do not match"},status=status.HTTP_400_BAD_REQUEST)
        user = CustomUser.objects.filter(username=username).exists()
        if user:
            return Response({"message": "This username is already taken"},status=status.HTTP_400_BAD_REQUEST)
        create_user = CustomUser.objects.create_user(username=username,password=password)
        if create_user:
            return Response({"message": "User created successfully"},status=status.HTTP_200_OK)
        return Response({"message": "User is not created"},status=status.HTTP_400_BAD_REQUEST)



class LOginApiview(APIView):
    def post(self, request):
        username = request.data.get("username")
        password = request.data.get("password")
        if not username or not password:
            return Response({"error": "All fields are required"},status=status.HTTP_400_BAD_REQUEST)
        user = authenticate(request, username=username, password=password)
        if user is not None:
            refresh = RefreshToken.for_user(user=user)
            return Response({
                "access": str(refresh.access_token),
                "refresh": str(refresh)
            }, status=status.HTTP_200_OK)
        return Response({"error": "Invalid credentials"},status=status.HTTP_400_BAD_REQUEST)



class RefreshTokenApiView(APIView):
    def post(self, request):
        serializer = TokenRefreshSerializer(data=request.data)
        try:
            serializer.is_valid(raise_exception=True)
            return Response(serializer.validated_data,status=status.HTTP_200_OK)
        except Exception as error:
            return Response({"error": str(error)},status=status.HTTP_400_BAD_REQUEST)



class LOgoutApiview(APIView):
    def post(self, request):
        token = request.data.get("refresh")
        if not token:
            return Response({"error": "Please set refresh token"},status=status.HTTP_400_BAD_REQUEST)
        try:
            refresh = RefreshToken(token)
            if refresh.payload["user_id"] != request.user.id:
                return Response({"error": "Invalid token"},status=status.HTTP_400_BAD_REQUEST)
            return Response({"message": "test"},status=status.HTTP_200_OK)
        except Exception as error:
            return Response({"error": str(error)},status=status.HTTP_400_BAD_REQUEST)



