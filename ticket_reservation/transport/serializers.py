from rest_framework import serializers
from .models import Transport

class transportSerializer(serializers.ModelSerializer):
    class Meta:
        model = Transport
        fields = '__all__'