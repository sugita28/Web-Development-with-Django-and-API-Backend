from rest_framework import serializers
from Core.models import items
from Core.models import home_items

class itemSerializer(serializers.ModelSerializer):
    class Meta:
        model = items
        fields = '__all__'

class home_itemSerializer(serializers.ModelSerializer):
    class Meta:
        model = home_items
        fields = '__all__'
