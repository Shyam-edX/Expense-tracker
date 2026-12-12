from rest_framework import serializers
from .models import Category, Expense
from django.contrib.auth.models import User

class RegisterSerializers(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=6)

    class Meta:
        model = User
        fields = ["id", "username", "email", "password"]

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)

class CategorySerializers(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["id", "name", "user"]
        read_only_fields=['user']

class ExpenseSerializers(serializers.ModelSerializer):
    class Meta:
        model = Expense
        fields = ["id", "title", "amount", "date", "category", "user"]
        read_only_fields=['user']

    def validate_category(self, category):
        if category.user != self.context['request'].user:
            raise serializers.ValidationError('This Category does not belong To You')
        return category