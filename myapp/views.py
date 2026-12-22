from django.shortcuts import render
from .serializer import CategorySerializer,FoodSerializer
from .models import Category,Food
from rest_framework.response import Response
from rest_framework.decorators import api_view
# Create your views here.

@api_view(["GET"])
def all_foods(request):
    data=Food.objects.all()
    food_serializer=FoodSerializer(data,many=True)
    json_data=food_serializer.data
    return Response(json_data)


