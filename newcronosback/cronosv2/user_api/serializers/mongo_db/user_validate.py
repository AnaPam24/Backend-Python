from rest_framework import serializers


class UserValidateGetSerializer(serializers.Serializer):
    """

    """
    username = serializers.CharField(required=True, allow_null=False, write_only=False)
    password = serializers.CharField(required=True, allow_null=False, write_only=False)
