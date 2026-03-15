from rest_framework import serializers
from rest_framework.validators import UniqueTogetherValidator
from user_api.models import UserProfile, UserType, Address
from django.contrib.auth.models import User


class UserProfileGetSerializer(serializers.ModelSerializer):
    """
    Serializer for currency table (transform complex data into Python native data like JSON or XML)
    """
    class Meta:
        model = UserProfile
        exclude = ['is_removed', 'created', 'modified']
        validators = []


class UserProfilePostSerializer(serializers.ModelSerializer):
    """
    Serializer for currency table (transform complex data into Python native data like JSON or XML)
    """
    mongo_id = serializers.CharField(required=False)
    user_id = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all().values_list('id', flat=True),
        required=True)
    type_id = serializers.PrimaryKeyRelatedField(
        queryset=UserType.objects.all().values_list('id', flat=True),
        required=True)
    user = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all().values_list('id', flat=True),
        required=False,
        write_only=True)
    type = serializers.PrimaryKeyRelatedField(
        queryset=UserType.objects.all().values_list('id', flat=True),
        required=False,
        write_only=True)
    sae_client = serializers.CharField(required=False)
    alias = serializers.CharField(required=False, allow_null=True)
    is_active = serializers.IntegerField(required=False)

    @staticmethod
    def validate_user_id(value):
        try:
            user_id = User.objects.get(pk=value)
        except User.DoesNotExist:
            user_id = None

        if user_id is None:
            raise serializers.ValidationError('This user id does not exist.')

        return value

    @staticmethod
    def validate_type_id(value):
        try:
            user_type_id = UserType.objects.get(pk=value)
        except UserType.DoesNotExist:
            user_type_id = None

        if user_type_id is None:
            raise serializers.ValidationError('This user type id not exists.')

        return value

    class Meta:
        model = UserProfile
        exclude = ['is_removed', 'created', 'modified']
        validators = [
            UniqueTogetherValidator(
                queryset=UserProfile.objects.all(),
                fields=['type_id', 'user_id'],
                message='The type_id and user_id attributes must be UNIQUE'
            )
        ]


class UserProfilePutSerializer(serializers.ModelSerializer):
    """
    Serializer for currency table (transform complex data into Python native data like JSON or XML)
    """
    mongo_id = serializers.CharField(required=False)
    user_id = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all().values_list('id', flat=True),
        required=False)
    type_id = serializers.PrimaryKeyRelatedField(
        queryset=UserType.objects.all().values_list('id', flat=True),
        required=False)
    address_id = serializers.PrimaryKeyRelatedField(
        queryset=Address.objects.all().values_list('id', flat=True),
        required=False)
    user = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all().values_list('id', flat=True),
        required=False)
    type = serializers.PrimaryKeyRelatedField(
        queryset=UserType.objects.all().values_list('id', flat=True),
        required=False)
    address = serializers.PrimaryKeyRelatedField(
        queryset=Address.objects.all().values_list('id', flat=True),
        required=False)
    sae_client = serializers.CharField(required=False)
    alias = serializers.CharField(required=False, allow_null=True)
    is_active = serializers.IntegerField(required=False)

    @staticmethod
    def validate_user_id(value):
        try:
            user_id = User.objects.get(pk=value)
        except User.DoesNotExist:
            user_id = None

        if user_id is None:
            raise serializers.ValidationError('This user id does not exist.')

        return value

    @staticmethod
    def validate_type_id(value):
        try:
            user_type_id = UserType.objects.get(pk=value)
        except UserType.DoesNotExist:
            user_type_id = None

        if user_type_id is None:
            raise serializers.ValidationError('This user type id not exists.')

        return value

    class Meta:
        model = UserProfile
        exclude = ['is_removed', 'created', 'modified']
        validators = [
            UniqueTogetherValidator(
                queryset=UserProfile.objects.all(),
                fields=['type_id', 'user_id'],
                message='The user_id and type_id attributes must be UNIQUE'
            )
        ]
