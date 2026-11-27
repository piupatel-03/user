from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny

from rest_framework_simplejwt.tokens import RefreshToken
from .serializers import RegisterSerializer
from .models import User

from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.exceptions import TokenError

from rest_framework import viewsets
from rest_framework.permissions import IsAdminUser

# Create your views here.



class RegisterAPIView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = RegisterSerializer(data=request.data) #Receives username and password from Postman.
        if serializer.is_valid():   #Checks whether the submitted data is valid.
            user = serializer.save()  #Calls the serializer's create() method, which uses your custom user manager to create the user.

            return Response(
                {
                    "message" : "User registered successfully",
                    "id" : user.id,
                    "username" : user.username
                },
                status=status.HTTP_201_CREATED
            )
        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )




class LoginAPIView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        username = request.data.get('username')
        password = request.data.get('password')

        try:
            user = User.objects.get(username=username)   #Searches for the username in your database.

        except User.DoseNotExist:
            return Response(
                {"error" : "Invalid username or password"},
                status=status.HTTP_401_UNAUTHORIZED
            )

        if not user.check_password(password):    #Checks the entered password against its stored hash.
            return Response(
                {"error" : "Invalid username or password"},
                status=status.HTTP_401_UNAUTHORIZED
            )

        refresh = RefreshToken.for_user(user)    #Generates JWT tokens for that user.

        return Response(
            {
                "message" : "login successful",
                "refresh" : str(refresh),
                "access" : str(refresh.access_token)
            },
            status=status.HTTP_200_OK
        )



class LogoutAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):

        refresh_token = request.data.get('refresh')

        if not refresh_token:
            return Response(
                {"error" : "Refresh token is required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            token = RefreshToken(refresh_token)
            token.blacklist()

            return Response(
                {"message" : "Logout successful"},
                status=status.HTTP_200_OK
            )

        except TokenError:
            return Response(
                {"error" : "Expired refresh token"},
                status=status.HTTP_400_BAD_REQUEST
            )

# user CRUD api

class UserViewSet(viewsets.ModelViewSet):

    queryset = User.objects.all()

    serializer_class = RegisterSerializer

    permission_classes = [IsAdminUser]  #Only admin users can access this viewset.