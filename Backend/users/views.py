from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth import authenticate
from rest_framework.authtoken.models import Token
from drf_yasg.utils import swagger_auto_schema
from .serializers import UserRegisterSerializer, UserLoginSerializer


@swagger_auto_schema(
    method="post",
    operation_summary="Register a new user",
    operation_description=(
        "Endpoint to register a new user in the system. "
        "This is required before a user can participate in voting. "
        "The request must include valid user information as defined in the `UserRegisterSerializer`. "
        "Upon successful registration, the API returns the new user's ID."
    ),
    request_body=UserRegisterSerializer,
    responses={
        201: "User registered successfully",
        400: "Validation error - the provided data did not pass validation checks"
    }
)
@api_view(["POST"])
def register_user(request):
    """
    Register User API Endpoint
    
    Args:
        request (Request): HTTP request object containing user registration data.
    
    Returns:
        Response: JSON response with either a success message and user ID (201 CREATED)
                  or validation errors (400 BAD REQUEST).
    
    Example Request:
    {
        "username": "john_doe",
        "email": "john@example.com",
        "password": "securepassword123"
    }
    
    Example Response (Success):
    {
        "message": "User registered successfully",
        "user_id": 1
    }
    
    Example Response (Failure):
    {
        "username": ["This field is required."],
        "password": ["This field may not be blank."]
    }
    """
    serializer = UserRegisterSerializer(data=request.data)
    if serializer.is_valid():
        user = serializer.save()
        return Response(
            {"message": "User registered successfully", "user_id": user.id},
            status=status.HTTP_201_CREATED
        )
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@swagger_auto_schema(
    method="post",
    operation_summary="User login",
    operation_description=(
        "Endpoint to authenticate a user with their username and password. "
        "If authentication is successful, an authentication token is returned. "
        "This token should be used for subsequent authorized API requests."
    ),
    request_body=UserLoginSerializer,
    responses={
        200: "Authentication successful - returns auth token",
        400: "Invalid credentials -  username or password is incorrect"
    }
)
@api_view(["POST"])
def login_user(request):
    """
    User Login API Endpoint
    
    Args:
        request (Request): HTTP request object containing login credentials.
    
    Returns:
        Response: JSON response containing an authentication token (200 OK) 
                  or an error message if credentials are invalid (400 BAD REQUEST).
    
    Example Request:
    {
        "username": "john_doe",
        "password": "securepassword123"
    }
    
    Example Response (Success):
    {
        "token": "9f3a1b6c2d4e5f7g8h9i0j1k2l3m4n5o"
    }
    
    Example Response (Failure):
    {
        "error": "Invalid credentials"
    }
    """
    serializer = UserLoginSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    username = serializer.validated_data["username"]
    password = serializer.validated_data["password"]

    user = authenticate(username=username, password=password)
    if user:
        token, created = Token.objects.get_or_create(user=user)
        return Response({"token": token.key}, status=status.HTTP_200_OK)
    return Response({"error": "Invalid credentials"}, status=status.HTTP_400_BAD_REQUEST)
