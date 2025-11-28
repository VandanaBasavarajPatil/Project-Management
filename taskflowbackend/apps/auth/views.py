"""
Views for TaskFlow authentication.
"""

from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.exceptions import InvalidToken
from django.contrib.auth import get_user_model, authenticate
from django.utils import timezone

from .serializers import (
    UserSerializer,
    RegisterSerializer,
    LoginSerializer,
    TokenObtainPairResponseSerializer,
    RefreshTokenResponseSerializer,
    ChangePasswordSerializer,
    UserUpdateSerializer,
    UserListSerializer,
)
from utils.decorators import log_activity

User = get_user_model()


class AuthViewSet(viewsets.ViewSet):
    """
    Authentication endpoints for user registration, login, and token management.
    """
    
    @action(
        detail=False,
        methods=['POST'],
        permission_classes=[AllowAny],
        url_path='register',
        url_name='register'
    )
    def register(self, request):
        """
        Register a new user.
        
        Request body:
            {
                "name": "John Doe",
                "email": "john@example.com",
                "password": "SecurePassword123!",
                "password2": "SecurePassword123!",
                "role": "EMPLOYEE"  # optional
            }
        """
        serializer = RegisterSerializer(data=request.data)
        
        if serializer.is_valid():
            user = serializer.save()
            
            # Generate tokens
            refresh = RefreshToken.for_user(user)
            
            return Response({
                'message': 'User registered successfully',
                'user': UserSerializer(user).data,
                'access': str(refresh.access_token),
                'refresh': str(refresh),
            }, status=status.HTTP_201_CREATED)
        
        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )
    
    @action(
        detail=False,
        methods=['POST'],
        permission_classes=[AllowAny],
        url_path='login',
        url_name='login'
    )
    @log_activity('LOGIN')
    def login(self, request):
        """
        Authenticate user and return tokens.
        
        Request body:
            {
                "email": "john@example.com",
                "password": "SecurePassword123!"
            }
        """
        serializer = LoginSerializer(data=request.data)
        
        if serializer.is_valid():
            user = serializer.validated_data['user']
            
            # Update last login
            user.update_last_login()
            
            # Generate tokens
            refresh = RefreshToken.for_user(user)
            
            return Response({
                'message': 'Login successful',
                'user': UserSerializer(user).data,
                'access': str(refresh.access_token),
                'refresh': str(refresh),
            }, status=status.HTTP_200_OK)
        
        return Response(
            serializer.errors,
            status=status.HTTP_401_UNAUTHORIZED
        )
    
    @action(
        detail=False,
        methods=['POST'],
        permission_classes=[IsAuthenticated],
        url_path='logout',
        url_name='logout'
    )
    @log_activity('LOGOUT')
    def logout(self, request):
        """
        Logout user by invalidating their tokens.
        """
        # Token blacklisting would be implemented here
        # For now, just return success message
        return Response({
            'message': 'Logout successful'
        }, status=status.HTTP_200_OK)
    
    @action(
        detail=False,
        methods=['POST'],
        permission_classes=[AllowAny],
        url_path='token/refresh',
        url_name='token_refresh'
    )
    def refresh_token(self, request):
        """
        Refresh access token using refresh token.
        
        Request body:
            {
                "refresh": "refresh_token_here"
            }
        """
        refresh_token = request.data.get('refresh')
        
        if not refresh_token:
            return Response(
                {'error': 'Refresh token is required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            refresh = RefreshToken(refresh_token)
            return Response({
                'access': str(refresh.access_token),
            }, status=status.HTTP_200_OK)
        except InvalidToken:
            return Response(
                {'error': 'Invalid refresh token'},
                status=status.HTTP_401_UNAUTHORIZED
            )
    
    @action(
        detail=False,
        methods=['GET'],
        permission_classes=[IsAuthenticated],
        url_path='me',
        url_name='current_user'
    )
    def current_user(self, request):
        """
        Get current authenticated user profile.
        """
        serializer = UserSerializer(request.user)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    @action(
        detail=False,
        methods=['PUT'],
        permission_classes=[IsAuthenticated],
        url_path='me',
        url_name='update_current_user'
    )
    def update_current_user(self, request):
        """
        Update current user profile.
        
        Request body:
            {
                "name": "Jane Doe",
                "avatar_url": "https://example.com/avatar.jpg"
            }
        """
        serializer = UserUpdateSerializer(
            request.user,
            data=request.data,
            partial=True
        )
        
        if serializer.is_valid():
            serializer.save()
            return Response(
                UserSerializer(request.user).data,
                status=status.HTTP_200_OK
            )
        
        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )
    
    @action(
        detail=False,
        methods=['POST'],
        permission_classes=[IsAuthenticated],
        url_path='change-password',
        url_name='change_password'
    )
    def change_password(self, request):
        """
        Change user password.
        
        Request body:
            {
                "old_password": "OldPassword123!",
                "new_password": "NewPassword456!",
                "new_password2": "NewPassword456!"
            }
        """
        serializer = ChangePasswordSerializer(data=request.data)
        
        if serializer.is_valid():
            user = request.user
            
            # Verify old password
            if not user.check_password(serializer.validated_data['old_password']):
                return Response(
                    {'error': 'Old password is incorrect'},
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            # Set new password
            user.set_password(serializer.validated_data['new_password'])
            user.save()
            
            return Response({
                'message': 'Password changed successfully'
            }, status=status.HTTP_200_OK)
        
        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


class UserViewSet(viewsets.ReadOnlyModelViewSet):
    """
    ViewSet for listing and retrieving user information.
    Only authenticated users can access.
    """
    queryset = User.objects.filter(is_active=True)
    serializer_class = UserListSerializer
    permission_classes = [IsAuthenticated]
    search_fields = ['name', 'email']
    ordering_fields = ['name', 'created_at']
    ordering = ['name']
    
    def get_queryset(self):
        """
        Filter users based on query parameters.
        """
        queryset = super().get_queryset()
        
        # Filter by role if specified
        role = self.request.query_params.get('role')
        if role:
            queryset = queryset.filter(role=role)
        
        return queryset
