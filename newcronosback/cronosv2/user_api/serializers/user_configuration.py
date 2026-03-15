from rest_framework import serializers
from rest_framework.validators import UniqueTogetherValidator
from ..models import UserConfiguration
from generic_api.models import Currency, Language, Unit
from django.contrib.auth.models import User


class UserConfigurationGetSerializer(serializers.ModelSerializer):
    """
    Serializer for currency table (transform complex data into Python native data like JSON or XML)
    """
    class Meta:
        model = UserConfiguration
        exclude = ['is_removed', 'created', 'modified']
        validators = []


class UserConfigurationPostSerializer(serializers.ModelSerializer):
    """
    Serializer for currency table (transform complex data into Python native data like JSON or XML)
    """
    currency_id = serializers.PrimaryKeyRelatedField(
        queryset=Currency.objects.all().values_list('id', flat=True),
        required=True)
    language_id = serializers.PrimaryKeyRelatedField(
        queryset=Language.objects.all().values_list('id', flat=True),
        required=True)
    unit_id = serializers.PrimaryKeyRelatedField(
        queryset=Unit.objects.all().values_list('id', flat=True),
        required=True)
    user_id = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all().values_list('id', flat=True),
        required=True)
    currency = serializers.PrimaryKeyRelatedField(
        queryset=Currency.objects.all().values_list('id', flat=True),
        required=False,
        write_only=True)
    language = serializers.PrimaryKeyRelatedField(
        queryset=Language.objects.all().values_list('id', flat=True),
        required=False,
        write_only=True)
    unit = serializers.PrimaryKeyRelatedField(
        queryset=Unit.objects.all().values_list('id', flat=True),
        required=False,
        write_only=True)
    user = serializers.PrimaryKeyRelatedField(
        queryset=False,
        required=False,
        write_only=True)

    @staticmethod
    def validate_currency_id(value):
        try:
            currency_id = Currency.objects.get(pk=value)
        except Currency.DoesNotExist:
            currency_id = None

        if currency_id is None:
            raise serializers.ValidationError('This currency id does not exist.')

        return value

    @staticmethod
    def validate_language_id(value):
        try:
            language_id = Language.objects.get(pk=value)
        except Language.DoesNotExist:
            language_id = None

        if language_id is None:
            raise serializers.ValidationError('This language id does not exist.')

        return value

    @staticmethod
    def validate_unit_id(value):
        try:
            unit_id = Unit.objects.get(pk=value)
        except Unit.DoesNotExist:
            unit_id = None

        if unit_id is None:
            raise serializers.ValidationError('This unit id does not exist.')

        return value

    @staticmethod
    def validate_user_id(value):
        try:
            user_id = User.objects.get(pk=value)
        except User.DoesNotExist:
            user_id = None

        if user_id is None:
            raise serializers.ValidationError('This user id does not exist.')

        return value

    class Meta:
        model = UserConfiguration
        exclude = ['is_removed', 'created', 'modified']
        validators = [
            UniqueTogetherValidator(
                queryset=UserConfiguration.objects.all(),
                fields=['currency_id', 'language_id', 'unit_id', 'user_id'],
                message='The currency_id, language_id, unit_id and user_id attributes must be UNIQUE'
            )
        ]


class UserConfigurationPutSerializer(serializers.ModelSerializer):
    """
    Serializer for currency table (transform complex data into Python native data like JSON or XML)
    """
    currency_id = serializers.PrimaryKeyRelatedField(
        queryset=Currency.objects.all().values_list('id', flat=True),
        required=False)
    language_id = serializers.PrimaryKeyRelatedField(
        queryset=Language.objects.all().values_list('id', flat=True),
        required=False)
    unit_id = serializers.PrimaryKeyRelatedField(
        queryset=Unit.objects.all().values_list('id', flat=True),
        required=False)
    user_id = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all().values_list('id', flat=True),
        required=False)
    currency = serializers.PrimaryKeyRelatedField(
        queryset=Currency.objects.all().values_list('id', flat=True),
        required=False)
    language = serializers.PrimaryKeyRelatedField(
        queryset=Language.objects.all().values_list('id', flat=True),
        required=False)
    unit = serializers.PrimaryKeyRelatedField(
        queryset=Unit.objects.all().values_list('id', flat=True),
        required=False)
    user = serializers.PrimaryKeyRelatedField(
        queryset=False)

    @staticmethod
    def validate_currency_id(value):
        try:
            currency_id = Currency.objects.get(pk=value)
        except Currency.DoesNotExist:
            currency_id = None

        if currency_id is None:
            raise serializers.ValidationError('This currency id does not exist.')

        return value

    @staticmethod
    def validate_language_id(value):
        try:
            language_id = Language.objects.get(pk=value)
        except Language.DoesNotExist:
            language_id = None

        if language_id is None:
            raise serializers.ValidationError('This language id does not exist.')

        return value

    @staticmethod
    def validate_unit_id(value):
        try:
            unit_id = Unit.objects.get(pk=value)
        except Unit.DoesNotExist:
            unit_id = None

        if unit_id is None:
            raise serializers.ValidationError('This unit id does not exist.')

        return value

    @staticmethod
    def validate_user_id(value):
        try:
            user_id = User.objects.get(pk=value)
        except User.DoesNotExist:
            user_id = None

        if user_id is None:
            raise serializers.ValidationError('This user id does not exist.')

        return value

    class Meta:
        model = UserConfiguration
        exclude = ['is_removed', 'created', 'modified']
        validators = [
            UniqueTogetherValidator(
                queryset=UserConfiguration.objects.all(),
                fields=['currency_id', ' language_id', 'unit_id', 'user_id'],
                message='The currency_id, language_id, unit_id and user_id attributes must be UNIQUE'
            )
        ]
