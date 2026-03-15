from rest_framework import serializers
from django.contrib.auth.models import User
from rest_framework.validators import UniqueValidator
from ..serializers.user_profile import UserProfileGetSerializer
from ..models import UserProfile
from generic_api.serializers.line import LineGetSerializer


class UserInfoGetSerializer(serializers.ModelSerializer):
    """

    """
    id = serializers.IntegerField(write_only=False, required=False)
    access_token = serializers.CharField(write_only=True, required=True)
    password = serializers.CharField(write_only=False, required=False)
    username = serializers.CharField(
        write_only=False,
        required=True,
        validators=[
            UniqueValidator(queryset=User.objects.all(), message='The username attribute must be UNIQUE')
        ]
    )
    first_name = serializers.CharField(required=False)
    last_name = serializers.CharField(required=False)
    email = serializers.EmailField(required=False, validators=[UniqueValidator(queryset=User.objects.all())])
    is_superuser = serializers.IntegerField(required=False, write_only=False)
    is_staff = serializers.IntegerField(required=False, write_only=False)
    is_active = serializers.IntegerField(required=False, write_only=False)
    date_joined = serializers.DateTimeField(required=False, write_only=False)
    last_login = serializers.DateTimeField(required=False, write_only=False)
    # Get reletad profiles
    profiles = UserProfileGetSerializer(many=True)
    # Get related lines
    # lines = LineGetSerializer(many=True)

    class Meta:
        """

        """
        model = User
        fields = '__all__'


class UserGetSerializer(serializers.ModelSerializer):
    """

    """
    password = serializers.CharField(write_only=True, required=False)
    username = serializers.CharField(
        write_only=False,
        required=True,
        validators=[
            UniqueValidator(queryset=User.objects.all(), message='The username attribute must be UNIQUE')
        ]
    )
    first_name = serializers.CharField(required=False)
    last_name = serializers.CharField(required=False)
    email = serializers.EmailField(required=False, validators=[UniqueValidator(queryset=User.objects.all())])
    is_superuser = serializers.IntegerField(required=False, write_only=False)
    is_staff = serializers.IntegerField(required=False, write_only=False)
    is_active = serializers.IntegerField(required=False, write_only=False)
    date_joined = serializers.DateTimeField(required=False, write_only=False)
    last_login = serializers.DateTimeField(required=False, write_only=False)

    class Meta:
        """

        """
        model = User
        fields = '__all__'
