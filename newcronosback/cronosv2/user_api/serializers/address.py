from rest_framework import serializers
from rest_framework.validators import UniqueTogetherValidator
from ..models import Address


class AddressGetSerializer(serializers.ModelSerializer):
    """
    Serializer for user_type table (transform complex data into Python native data like JSON or XML)
    """

    class Meta:
        model = Address
        exclude = ['is_removed', 'created', 'modified']
        validators = []


class AddressPostSerializer(serializers.ModelSerializer):
    """
    Serializer for user_type table (transform complex data into Python native data like JSON or XML)
    """
    name = serializers.CharField(required=True)

    class Meta:
        model = Address
        exclude = ['is_removed', 'created', 'modified']
        validators = [
            UniqueTogetherValidator(
                queryset=Address.objects.all(),
                fields=['name'],
                message='The name attribute must be UNIQUE'
            )
        ]


class AddressPutSerializer(serializers.ModelSerializer):
    """
    Serializer for user_type table (transform complex data into Python native data like JSON or XML)
    """
    name = serializers.CharField(required=False)

    class Meta:
        model = Address
        exclude = ['is_removed', 'created', 'modified']
        validators = []
