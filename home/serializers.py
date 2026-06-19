from rest_framework import serializers
from .models import student

class studentserilazers(serializers.ModelSerializer):

    class Meta:
        model = student
        fields = '__all__'


class LoginSerilazers(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField()



