from rest_framework import serializers
from .models import *
import pdb

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ('username', 'email', 'password', 'role')

        def create(self, validated_data):
            user = User.objects.create(
                username=validated_data['username'],
                email=validated_data['email'],
                password=validated_data['password'],
                role=validated_data['role']
            )
            return user

class LoginSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ('username', 'password')

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ('name')

        def create(self, validated_data):
            category = Category.objects.create(
                name=validated_data['name']
            )
            return category
        
class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'

        def create(self, validated_data):
            product = Product.objects.create(
                name=validated_data['name'],
                category_id=validated_data['category_id'],
                description=validated_data['description'],
                price=validated_data['price'], 
                status=validated_data['status']
            )
            return product
            