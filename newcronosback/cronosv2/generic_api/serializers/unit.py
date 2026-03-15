from rest_framework import serializers
from rest_framework.validators import UniqueTogetherValidator
from ..models import Unit


class UnitGetSerializer(serializers.ModelSerializer):
    """
    Serializer for currency table (transform complex data into Python native data like JSON or XML)
    """
    class Meta:
        model = Unit
        exclude = ['is_removed', 'created', 'modified']
        validators = []


class UnitPostSerializer(serializers.ModelSerializer):
    """
    Serializer for currency table (transform complex data into Python native data like JSON or XML)
    """

    name = serializers.CharField(required=True)
    symbol = serializers.CharField(required=True)
    description = serializers.CharField(required=False)

    class Meta:
        model = Unit
        exclude = ['is_removed', 'created', 'modified']
        validators = [
            UniqueTogetherValidator(
                queryset=Unit.objects.all(),
                fields=['name', 'symbol'],
                message='The name and symbol attributes must be UNIQUE'
            )
        ]


class UnitPutSerializer(serializers.ModelSerializer):
    """
    Serializer for currency table (transform complex data into Python native data like JSON or XML)
    """

    name = serializers.CharField(required=False)
    symbol = serializers.CharField(required=False)
    description = serializers.CharField(required=False)

    class Meta:
        model = Unit
        exclude = ['is_removed', 'created', 'modified']
        validators = []
