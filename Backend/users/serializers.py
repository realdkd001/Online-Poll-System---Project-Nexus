from rest_framework import serializers
from django.contrib.auth import get_user_model
from rest_framework.authtoken.models import Token

User = get_user_model()


class UserRegisterSerializer(serializers.ModelSerializer):
    """
    Serializer for registering a new user.

    Handles creation of a new user including optional phone number
    and ensures password is write-only and has a minimum length.
    Automatically creates an auth token for the new user.
    """

    password = serializers.CharField(
        write_only=True, 
        min_length=6, 
        help_text="Password must be at least 6 characters long"
    )
    phone_number = serializers.CharField(
        required=False, 
        allow_blank=True, 
        help_text="Optional contact phone number"
    )

    class Meta:
        model = User
        fields = ["username", "email", "password", "phone_number"]

    def create(self, validated_data):
        """
        Create and return a new user instance, with an authentication token.
        """
        user = User.objects.create_user(**validated_data)
        # Automatically create auth token
        Token.objects.create(user=user)
        return user


class UserLoginSerializer(serializers.Serializer):
    """
    Serializer for user login.

    Accepts username and password for authentication.
    """

    username = serializers.CharField(
        required=True, 
        help_text="The username of the user"
    )
    password = serializers.CharField(
        write_only=True, 
        required=True, 
        help_text="The password of the user"
    )
