from rest_framework import serializers
from dj_rest_auth.registration.serializers import RegisterSerializer
from dj_rest_auth.serializers import UserDetailsSerializer
from .models import User
from django.contrib.auth import get_user_model

UserModel = get_user_model()


class CustomRegisterSerializer(RegisterSerializer):
    nickname = serializers.CharField(required=True, allow_blank=False, max_length=255)

    # def get_cleaned_data(self):
    #     return{
    #         'username': self.validated_data.get('username',''),
    #         # 'email': self.validated_data.get('email',''),
    #         'password1':self.validated_data.get('password1',''),
    #         # 'password2':self.validated_data.get('password2',''),
    #         'nickname': self.validated_data.get('nickname',''),
    #     }
    def get_cleaned_data(self):
        return {
            "username": self.validated_data.get("username", ""),
            "password1": self.validated_data.get("password1", ""),
            "nickname": self.validated_data.get("nickname", ""),
            "email": self.validated_data.get("email", ""),
        }


class CustomUserDetailsSerializer(UserDetailsSerializer):
    class Meta:
        extra_fields = []
        # see https://github.com/iMerica/dj-rest-auth/issues/181
        # UserModel.XYZ causing attribute error while importing other
        # classes from `serializers.py`. So, we need to check whether the auth model has
        # the attribute or not
        if hasattr(UserModel, "USERNAME_FIELD"):
            extra_fields.append(UserModel.USERNAME_FIELD)
        if hasattr(UserModel, "EMAIL_FIELD"):
            extra_fields.append(UserModel.EMAIL_FIELD)
        if hasattr(UserModel, "first_name"):
            extra_fields.append("first_name")
        if hasattr(UserModel, "last_name"):
            extra_fields.append("last_name")
        if hasattr(UserModel, "nickname"):
            extra_fields.append("nickname")
        model = UserModel
        fields = ("pk", *extra_fields)
        read_only_fields = ("username",)
