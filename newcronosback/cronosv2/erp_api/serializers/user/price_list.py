from rest_framework import serializers
from rest_framework.validators import UniqueTogetherValidator
from ...models import PriceList, PriceListUserProfiles
from user_api.models import UserProfile


class UserPriceListGetSerializer(serializers.ModelSerializer):
    """
    Serializer for currency table (transform complex data into Python native data like JSON or XML)
    """
    profile = serializers.PrimaryKeyRelatedField(
        queryset=UserProfile.objects.all().values_list('id', flat=True),
        required=False,
        write_only=True)
    price_list = serializers.PrimaryKeyRelatedField(
        queryset=PriceList.objects.all().values_list('id', flat=True),
        required=False,
        write_only=True)
    user_profile_id = serializers.PrimaryKeyRelatedField(
        queryset=UserProfile.objects.all().values_list('id', flat=True),
        required=True)
    price_list_id = serializers.PrimaryKeyRelatedField(
        queryset=PriceList.objects.all().values_list('id', flat=True),
        required=False)

    @staticmethod
    def validate_user_profile_id(value):
        try:
            profile_id = UserProfile.objects.get(pk=value)
        except UserProfile.DoesNotExist:
            profile_id = None

        if profile_id is None:
            raise serializers.ValidationError('This user profile id does not exists.')

        return value

    @staticmethod
    def validate_price_list_id(value):
        try:
            price_list_id = PriceList.objects.get(pk=value)
        except PriceList.DoesNotExist:
            price_list_id = None

        if price_list_id is None:
            raise serializers.ValidationError('This price list id does not exists.')

        return value

    class Meta:
        model = PriceListUserProfiles
        exclude = ['user_profile']
        validators = []


class UserPriceListPostSerializer(serializers.ModelSerializer):
    """
    Serializer for currency table (transform complex data into Python native data like JSON or XML)
    """
    profile = serializers.PrimaryKeyRelatedField(
        queryset=UserProfile.objects.all().values_list('id', flat=True),
        required=False,
        write_only=True)
    price_list = serializers.PrimaryKeyRelatedField(
        queryset=PriceList.objects.all().values_list('id', flat=True),
        required=False,
        write_only=True)
    user_profile_id = serializers.PrimaryKeyRelatedField(
        queryset=UserProfile.objects.all().values_list('id', flat=True),
        required=True)
    price_list_id = serializers.PrimaryKeyRelatedField(
        queryset=PriceList.objects.all().values_list('id', flat=True),
        required=True)

    @staticmethod
    def validate_user_profile_id(value):
        try:
            profile_id = UserProfile.objects.get(pk=value)
        except UserProfile.DoesNotExist:
            profile_id = None

        if profile_id is None:
            raise serializers.ValidationError('This user profile id does not exists.')

        return value

    @staticmethod
    def validate_price_list_id(value):
        try:
            price_list_id = PriceList.objects.get(pk=value)
        except PriceList.DoesNotExist:
            price_list_id = None

        if price_list_id is None:
            raise serializers.ValidationError('This price list id does not exists.')

        return value

    class Meta:
        model = PriceListUserProfiles
        exclude = ['user_profile']
        validators = [
            UniqueTogetherValidator(
                queryset=PriceListUserProfiles.objects.all(),
                fields=['price_list_id', 'user_profile_id'],
                message='The name attribute must be UNIQUE'
            )
        ]


class UserPriceListDeleteSerializer(serializers.ModelSerializer):
    """
    Serializer for currency table (transform complex data into Python native data like JSON or XML)
    """
    profile = serializers.PrimaryKeyRelatedField(
        queryset=UserProfile.objects.all().values_list('id', flat=True),
        required=False,
        write_only=True)
    price_list = serializers.PrimaryKeyRelatedField(
        queryset=PriceList.objects.all().values_list('id', flat=True),
        required=False,
        write_only=True)
    user_profile_id = serializers.PrimaryKeyRelatedField(
        queryset=UserProfile.objects.all().values_list('id', flat=True),
        required=True)
    price_list_id = serializers.PrimaryKeyRelatedField(
        queryset=PriceList.objects.all().values_list('id', flat=True),
        required=True)

    @staticmethod
    def validate_user_profile_id(value):
        try:
            profile_id = UserProfile.objects.get(pk=value)
        except UserProfile.DoesNotExist:
            profile_id = None

        if profile_id is None:
            raise serializers.ValidationError('This user profile id does not exists.')

        return value

    @staticmethod
    def validate_price_list_id(value):
        try:
            price_list_id = PriceList.objects.get(pk=value)
        except PriceList.DoesNotExist:
            price_list_id = None

        if price_list_id is None:
            raise serializers.ValidationError('This price list id does not exists.')

        return value

    class Meta:
        model = PriceListUserProfiles
        exclude = ['user_profile']
        validators = []
