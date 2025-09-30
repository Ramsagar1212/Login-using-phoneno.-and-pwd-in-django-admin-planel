from rest_framework import serializers
from django.contrib.auth import authenticate

class PhoneLoginSerializer(serializers.Serializer):
    phone = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(username=data["phone"], password=data["password"])
        if user is None:
            raise serializers.ValidationError("Invalid phone or password")
        data["user"] = user
        return data
