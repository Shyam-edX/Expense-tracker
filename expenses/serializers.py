from rest_framework import serializers
from .models import Category, Expense

class CategorySerializers(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = "__all__"

class ExpenseSerializers(serializers.ModelSerializer):
    class Meta:
        model = Expense
        fields = "__all__"