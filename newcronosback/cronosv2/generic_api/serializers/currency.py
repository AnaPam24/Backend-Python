from rest_framework import serializers
from rest_framework.validators import UniqueTogetherValidator
from ..models import Currency


class CurrencyGetSerializer(serializers.ModelSerializer):
    """
    Serializer for currency table (transform complex data into Python native data like JSON or XML)
    """
    class Meta:
        model = Currency
        exclude = ['is_removed', 'created', 'modified']
        validators = []


class CurrencyPostSerializer(serializers.ModelSerializer):
    """
    Serializer for currency table (transform complex data into Python native data like JSON or XML)
    """

    description = serializers.CharField(required=False)

    class Meta:
        model = Currency
        exclude = ['is_removed', 'created', 'modified']
        validators = [
            UniqueTogetherValidator(
                queryset=Currency.objects.all(),
                fields=['name', 'code', 'symbol'],
                message='The name, code and symbol attributes must be UNIQUE'
            )
        ]


class CurrencyPutSerializer(serializers.ModelSerializer):
    """
    Serializer for currency table (transform complex data into Python native data like JSON or XML)
    """

    name = serializers.CharField(required=True)
    description = serializers.CharField(required=False)
    code = serializers.CharField(required=False)
    symbol = serializers.CharField(required=False)

    class Meta:
        model = Currency
        exclude = ['is_removed', 'created', 'modified']
        validators = []
