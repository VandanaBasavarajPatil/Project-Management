"""
Serializers for TaskFlow authentication.
"""

from rest_framework import serializers
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError

User = get_user_model()


class UserSerializer(serializers.ModelSerializer):
    """
    Serializer for User model - read only public data.
    """
    full_name = serializers.CharField(source='get_full_name', read_only=True)
    short_name = serializers.CharField(source='get_short_name', read_only=True)
    is_scrum_master = serializers.BooleanField(read_only=True)
    is_employee = serializers.BooleanField(read_only=True)
    
    class Meta:
        model = User
        fields = [
            'id',
            'name',
            'full_name',
            'short_name',
            'email',
            'avatar_url',
            'role',
            'is_scrum_master',
            'is_employee',
            'is_active',
            'created_at',
            'updated_at',
        ]
        read_only_fields = [
            'id',
            'full_name',
            'short_name',
            'is_scrum_master',
            'is_employee',
            'created_at',
            'updated_at',
        ]


class RegisterSerializer(serializers.ModelSerializer):
    """
    Serializer for user registration.
    """
    password = serializers.CharField(
        write_only=True,
        required=True,
        validators=[validate_password],
        help_text='Password must be at least 8 characters and contain uppercase, lowercase, digit, and special character'
    )
    password2 = serializers.CharField(
        write_only=True,
        required=True,
        help_text='Password confirmation'
    )
    
    class Meta:
        model = User
        fields = [
            'id',
            'name',
            'email',
            'password',
            'password2',
            'role',
        ]
        extra_kwargs = {
            'name': {'required': True},
            'email': {'required': True},
            'role': {'required': False},
        }
    
    def validate(self, attrs):
        """
        Validate that passwords match.
        """
        if attrs['password'] != attrs['password2']:
            raise serializers.ValidationError({
                'password': 'Password fields did not match.'
            })
        
        # Validate email is not already in use
        if User.objects.filter(email=attrs['email']).exists():
            raise serializers.ValidationError({
                'email': 'This email is already registered.'
            })
        
        return attrs
    
    def create(self, validated_data):
        """
        Create a new user instance.
        """
        validated_data.pop('password2')
        
        user = User.objects.create_user(
            email=validated_data['email'],
            name=validated_data['name'],
            password=validated_data['password'],
            role=validated_data.get('role', User.Role.EMPLOYEE),
        )
        
        return user


class LoginSerializer(serializers.Serializer):
    """
    Serializer for user login.
    """
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)
    
    def validate(self, attrs):
        """
        Validate email and password.
        """
        from django.contrib.auth import authenticate
        
        user = authenticate(
            username=attrs['email'],
            password=attrs['password']
        )
        
        if not user:
            raise serializers.ValidationError('Invalid email or password.')
        
        if not user.is_active:
            raise serializers.ValidationError('User account is disabled.')
        
        attrs['user'] = user
        return attrs


class TokenObtainPairResponseSerializer(serializers.Serializer):
    """
    Serializer for JWT token response.
    """
    access = serializers.CharField()
    refresh = serializers.CharField()
    user = UserSerializer()


class RefreshTokenResponseSerializer(serializers.Serializer):
    """
    Serializer for refresh token response.
    """
    access = serializers.CharField()


class ChangePasswordSerializer(serializers.Serializer):
    """
    Serializer for changing password.
    """
    old_password = serializers.CharField(write_only=True, required=True)
    new_password = serializers.CharField(
        write_only=True,
        required=True,
        validators=[validate_password]
    )
    new_password2 = serializers.CharField(
        write_only=True,
        required=True
    )
    
    def validate(self, attrs):
        """
        Validate passwords.
        """
        if attrs['new_password'] != attrs['new_password2']:
            raise serializers.ValidationError({
                'new_password': 'Password fields did not match.'
            })
        
        return attrs


class UserUpdateSerializer(serializers.ModelSerializer):
    """
    Serializer for updating user profile.
    """
    
    class Meta:
        model = User
        fields = [
            'name',
            'avatar_url',
        ]
    
    def validate_name(self, value):
        """
        Validate name is not empty.
        """
        if not value or not value.strip():
            raise serializers.ValidationError('Name cannot be empty.')
        return value


class UserListSerializer(serializers.ModelSerializer):
    """
    Serializer for listing users.
    """
    full_name = serializers.CharField(source='get_full_name', read_only=True)
    
    class Meta:
        model = User
        fields = [
            'id',
            'name',
            'full_name',
            'email',
            'avatar_url',
            'role',
            'is_active',
            'created_at',
        ]
        read_only_fields = fields