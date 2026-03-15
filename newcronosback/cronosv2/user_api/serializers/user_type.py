from rest_framework import serializers
from rest_framework.validators import UniqueTogetherValidator
from user_api.models import UserType


class UserTypeGetSerializer(serializers.ModelSerializer):
    """
    Serializer for user_type table (transform complex data into Python native data like JSON or XML)
    """

    class Meta:
        model = UserType
        exclude = ['is_removed', 'created', 'modified']
        validators = []


class UserTypePostSerializer(serializers.ModelSerializer):
    """
    Serializer for user_type table (transform complex data into Python native data like JSON or XML)
    """
    name = serializers.CharField(required=True)
    description = serializers.CharField(required=False)
    mongo_collection_name = serializers.CharField(required=True)

    class Meta:
        model = UserType
        exclude = ['is_removed', 'created', 'modified']
        validators = [
            UniqueTogetherValidator(
                queryset=UserType.objects.all(),
                fields=['name', 'mongo_collection_name'],
                message='The name and mongo_collection_name attributes must be UNIQUE'
            )
        ]


class UserTypePutSerializer(serializers.ModelSerializer):
    """
    Serializer for user_type table (transform complex data into Python native data like JSON or XML)
    """
    name = serializers.CharField(required=False)
    description = serializers.CharField(required=False)
    mongo_collection_name = serializers.CharField(required=False)

    class Meta:
        model = UserType
        exclude = ['is_removed', 'created', 'modified']
        validators = []
