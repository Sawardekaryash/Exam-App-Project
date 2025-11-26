from rest_framework import serializers
from .models import UserData , Questions 

class userdataserilizer(serializers.ModelSerializer):
    class Meta:
        model = UserData
        fields = '__all__'



class questiondataserilizer1(serializers.ModelSerializer):
    class Meta:
        model = Questions
        fields = '__all__'        