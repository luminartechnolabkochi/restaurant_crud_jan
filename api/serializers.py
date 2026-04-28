
from rest_framework import serializers

from api.models import Restaurant,Dish

class RestaturentSerializer(serializers.ModelSerializer):

    class Meta:

        model = Restaurant

        fields = "__all__"

        read_only_fields=["id","is_active","created_at"]



class DishSerializer(serializers.ModelSerializer):

    class Meta:

        model= Dish

        fields = "__all__"

        read_only_fields=["id","restaurant","is_available","created_at"]