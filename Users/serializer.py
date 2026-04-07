from rest_framework import serializers
from .models import Student, CustomUser

class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = "__all__"

class RegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = [
            'email',
            'username',
            'password',
            'first_name',
            'last_name'
            ]
        extra_kwargs =  {
            'password': {'write_only': True}
        }

    def create(self, validate_data):
        user = CustomUser.objects.create_user(**validate_data)
        return user