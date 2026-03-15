from rest_framework import serializers
from generic_api.models import Line, ProductCategory, Product, LineUserProfiles
from user_api.models import UserProfile


class QuoterLinesGetSerializer(serializers.ModelSerializer):
    """
    Serializer for currency table (transform complex data into Python native data like JSON or XML)
    """
    line = serializers.PrimaryKeyRelatedField(queryset=Line.objects.all().values_list('id', flat=True), required=False)
    user_profile = serializers.PrimaryKeyRelatedField(queryset=UserProfile.objects.all().values_list('id', flat=True),
                                                      required=False)

    line_id = serializers.IntegerField(required=False, allow_null=False, write_only=False)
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

    @staticmethod
    def validate_line_id(value):
        try:
            line_id = Line.objects.get(pk=value)
        except Line.DoesNotExist:
            line_id = None

        if line_id is None:
            raise serializers.ValidationError('This line id does not exist.')

        return value

    class Meta:
        model = LineUserProfiles
        exclude = []
        validators = []
