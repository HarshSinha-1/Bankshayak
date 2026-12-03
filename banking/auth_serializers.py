
from django.contrib.auth.models import User
from rest_framework import serializers

from .models import Customers, CustomerProfile


class CustomerRegistrationSerializer(serializers.Serializer):
    username = serializers.CharField(max_length=150)
    password = serializers.CharField(
        write_only=True,
        min_length=12,
        trim_whitespace=False,
    )
    customer_code = serializers.CharField(max_length=20)

    def validate_username(self, value):
        if User.objects.filter(username=value).exists():
            raise serializers.ValidationError("Username already exists.")
        return value

    def validate_customer_code(self, value):
        if not Customers.objects.filter(customer_code=value).exists():
            raise serializers.ValidationError("Invalid customer code.")

        if CustomerProfile.objects.filter(customer__customer_code=value).exists():
            raise serializers.ValidationError(
                "This customer already has a login."
            )

        return value

    def create(self, validated_data):
        customer = Customers.objects.get(
            customer_code=validated_data["customer_code"]
        )

        user = User.objects.create_user(
            username=validated_data["username"],
            password=validated_data["password"],
        )

        CustomerProfile.objects.create(
            user=user,
            customer=customer,
        )

        return user


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField()
    