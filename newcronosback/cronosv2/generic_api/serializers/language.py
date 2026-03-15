from rest_framework import serializers
from rest_framework.validators import UniqueTogetherValidator
from ..models import Language


class LanguageGetSerializer(serializers.ModelSerializer):
    """
    Serializer for user_type table (transform complex data into Python native data like JSON or XML)
    """
    class Meta:
        model = Language
        exclude = ['is_removed', 'created', 'modified']
        validators = []


class LanguagePostSerializer(serializers.ModelSerializer):
    """
    Serializer for user_type table (transform complex data into Python native data like JSON or XML)
    """
    class Meta:
        model = Language
        exclude = ['is_removed', 'created', 'modified']
        validators = [
            UniqueTogetherValidator(
                queryset=Language.objects.all(),
                fields=['name', 'code'],
                message='The name and code attributes must be UNIQUE'
            )
        ]


class LanguagePutSerializer(serializers.ModelSerializer):
    """
    Serializer for user_type table (transform complex data into Python native data like JSON or XML)
    """

    name = serializers.CharField(required=False)
    code = serializers.CharField(required=False)

    class Meta:
        model = Language
        exclude = ['is_removed', 'created', 'modified']
        validators = []