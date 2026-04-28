from django.shortcuts import render

from api.serializers import RestaturentSerializer,DishSerializer

from api.models import Restaurant,Dish

from rest_framework.viewsets import ModelViewSet

from rest_framework.views import APIView
from rest_framework.response import Response

class RestaurentViewsetView(ModelViewSet):

    serializer_class = RestaturentSerializer

    queryset  = Restaurant.objects.all()

# Url : localhost:8000/api/restaurant/{pk}/dish/
# method:post
# body:{name:"tea","decsription":"normal tea","price":15,"quantity":1}


class DishCreateView(APIView):


    def post(self,request,*args,**kwargs):

        id = kwargs.get("pk")

        rest_obj = Restaurant.objects.get(id=id)

        form_data = request.data

        serializer_instance =  DishSerializer(data = form_data)

        if serializer_instance.is_valid():

            serializer_instance.save(restaurant=rest_obj)
            # clened_data = serializer_instance.validated_data
            # Dish.objects.create(**clened_data,restaurant=rest_obj)

            return Response(data=serializer_instance.data)
        else:

            return Response(data=serializer_instance.errors)



