from django.shortcuts import render
from rest_framework.views import APIView
from .serializers import *
from rest_framework.authtoken.models import Token
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
import pdb

token_key = None

# Create your views here.
class HomeView(APIView):
    permission_classes = []
    def get(self, request):
        data = {
            'message': 'Welcome to the CP360Bazar!',
            'available_endpoints': {
            'register': '/cp360/register/',
            }
        }
        return Response(data, status=status.HTTP_200_OK)

class RegisterView(APIView):
    serializer_class = RegisterSerializer
    permission_classes = []

    def get(self, request):
        data = {
            'message': 'Please register yourself first'
            }
        return Response(data, status=status.HTTP_200_OK)

    def post(self, request, *args, **kwargs):
        
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        data = {
            'message': 'User registered successfully.',
            }
        return Response(data, status=status.HTTP_201_CREATED)

class LoginView(APIView):
    serializer_class = LoginSerializer
    permission_classes = []
    def get(self, request):
        data = {
            'message': 'Please enter your credentials'
        }
        return Response(data, status=status.HTTP_200_OK)

    def post(self, request):
        user = authenticate(username=request.data['username'], password=request.data['password'])
        if user is not None:
            token = Token.objects.create(user=user)
            token_key = token.key
            data = {
            'message': 'User login successfully.',
            'token':token.key
            }
            return Response(data, status=status.HTTP_202_ACCEPTED)
        else:
            return Response({'error': 'Invalid credentials'}, status=status.HTTP_404_NOT_FOUND)

class LogoutView(APIView):
    def post(self, request, format=None):
        if request.user.auth_token:
            request.user.auth_token.delete()
            token_key = None
            data = {
            'message': 'User logged out successfully.'
        }
        return Response(status=status.HTTP_200_OK)

class CategoryView(APIView):
    serializer_class = CategorySerializer
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        category_list = Category.objects.all()
        serializer_category = CategorySerializer 
        data = {
            'message': 'Category List',
            'category_list':serializer_category
        }
        return Response(data, status=status.HTTP_200_OK)

    def post(self, request, *args, **kwargs):
        serializer_category = self.get_serializer(data=request.data)
        serializer_category.is_valid(raise_exception=True)
        serializer_category.save()
        data = {
            'message': 'Record saved successfully',
            'category':serializer_category
        }
        return Response(data, status=status.HTTP_201_CREATED)

    def put(self, request, cat_id, format=None):
        category = Category.objects.filter(id=cat_id)
        if category is not None:
            serializer_category = CategorySerializer(category, data=request.data) 
            serializer_category.is_valid()
            serializer_category.save()
            data = {
            'message': 'Record updated successfully',
            'category':serializer_category
            }
            return Response(data, status=status.HTTP_200_OK)
        else:
            return Response({'error': 'Category not found.'}, status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, cat_id):
        category = Category.objects.get(id=cat_id)
        if category is not None:
            category.delete()
            data = {
            'message': 'Record deleted successfully',
            }
            return Response(data, status=status.HTTP_200_OK)
        else:
            return Response({'error': 'Category not found.'}, status=status.HTTP_404_NOT_FOUND)





