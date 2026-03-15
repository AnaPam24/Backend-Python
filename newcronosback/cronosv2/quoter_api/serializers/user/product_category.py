from rest_framework import serializers
from user_api.models import UserProfile


class QuoterProductCategoriesGetSerializer(serializers.Serializer):
    """
    Serializer for currency table (transform complex data into Python native data like JSON or XML)
    """
    user_profile_id = serializers.IntegerField(required=False, allow_null=False, write_only=False)

    @staticmethod
    def validate_user_profile_id(value):
        try:
            user_profile_id = UserProfile.objects.get(pk=value)
        except UserProfile.DoesNotExist:
            user_profile_id = None

        if user_profile_id is None:
            raise serializers.ValidationError('This profile id does not exist.')

        return value
