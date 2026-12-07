from rest_framework import serializers
from .models import Category, Expense
from django.contrib.auth.models import User

class RegisterSerializers(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=6)

    class Meta:
        model = User
        fields = "__all__"

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)

class CategorySerializers(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = "__all__"

class ExpenseSerializers(serializers.ModelSerializer):
    class Meta:
        model = Expense
        fields = "__all__"