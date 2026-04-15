from rest_framework import serializers
from .models import Category, Pet


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["id", "name"]


class PetSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source="category.name", read_only=True)

    class Meta:
        model = Pet
        fields = ["id", "name", "category", "category_name", "status", "age", "created_at"]
        read_only_fields = ["created_at"]

    def validate_status(self, value):
        allowed = ["available", "pending", "sold"]
        if value not in allowed:
            raise serializers.ValidationError(f"Status must be one of: {allowed}")
        return value

    def validate_age(self, value):
        if value < 0:
            raise serializers.ValidationError("Age cannot be negative.")
        return value
