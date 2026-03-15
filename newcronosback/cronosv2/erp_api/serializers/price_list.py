from rest_framework import serializers
from rest_framework.validators import UniqueTogetherValidator
from ..models import PriceList
from user_api.models import UserProfile


class PriceListGetSerializer(serializers.ModelSerializer):
    """
    Serializer for currency table (transform complex data into Python native data like JSON or XML)
    """
    user_profiles = serializers.PrimaryKeyRelatedField(
        queryset=UserProfile.objects.all().values_list('id', flat=True),
        required=False,
        write_only=True)

    class Meta:
        model = PriceList
        exclude = ['is_removed', 'created', 'modified']
        validators = []


class PriceListPostSerializer(serializers.ModelSerializer):
    """
    Serializer for currency table (transform complex data into Python native data like JSON or XML)
    """
    name = serializers.CharField(required=True)
    description = serializers.CharField(required=False, allow_null=True)
    user_profiles = serializers.PrimaryKeyRelatedField(
        queryset=UserProfile.objects.all().values_list('id', flat=True),
        required=False,
        write_only=True)

    class Meta:
        model = PriceList
        exclude = ['is_removed', 'created', 'modified']
        validators = [
            UniqueTogetherValidator(
                queryset=PriceList.objects.all(),
                fields=['name'],
                message='The name attribute must be UNIQUE'
            )
        ]


class PriceListPutSerializer(serializers.ModelSerializer):
    """
    Serializer for currency table (transform complex data into Python native data like JSON or XML)
    """
    name = serializers.CharField(required=False)
    description = serializers.CharField(required=False, allow_null=True)
    user_profiles = serializers.PrimaryKeyRelatedField(
        queryset=UserProfile.objects.all().values_list('id', flat=True),
        required=False,
        write_only=True)

    class Meta:
        model = PriceList
        exclude = ['is_removed', 'created', 'modified']
        validators = [
            UniqueTogetherValidator(
                queryset=PriceList.objects.all(),
                fields=['name'],
                message='The name attribute must be UNIQUE'
            )
        ]
