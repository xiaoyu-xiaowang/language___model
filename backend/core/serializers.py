from rest_framework import serializers
from .models import StyleDictionary, CustomDictionary, TransferRecord, SystemLog
from django.contrib.auth.models import User

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email']

class StyleDictionarySerializer(serializers.ModelSerializer):
    class Meta:
        model = StyleDictionary
        fields = '__all__'

class CustomDictionarySerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomDictionary
        fields = '__all__'

class TransferRecordSerializer(serializers.ModelSerializer):
    class Meta:
        model = TransferRecord
        fields = '__all__'

class SystemLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = SystemLog
        fields = '__all__'
