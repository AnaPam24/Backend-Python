from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework_simplejwt.views import TokenObtainPairView
from ..utils.custom_response import CustomResponse
from rest_framework import status
from user_api.models import User


class MyTokenObtainPairSerializer(TokenObtainPairSerializer):

    def validate(self, attrs):

        # The default result (access/refresh tokens)
        data = super(MyTokenObtainPairSerializer, self).validate(attrs)

        data.update({'id': self.user.id})
        data.update({'username': self.user.username})
        data.update({'email': self.user.email})
        user = CustomResponse(data=data, status_code=status.HTTP_200_OK)

        # Custom data you want to include
        # data.update({'user': self.user.username})
        # data.update({'id': self.user.id})

        # and everything else you want to send in the response
        return user.response_data


class MyTokenObtainPairView(TokenObtainPairView):
    serializer_class = MyTokenObtainPairSerializer
