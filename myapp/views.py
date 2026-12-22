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

@api_view(["POST"])
def add_food(request):
    print(request.data)
    food_serializer=FoodSerializer(data=request.data)
    if food_serializer.is_valid():
        food_serializer.save()
        return Response("New Food item Added")
    return Response(food_serializer.errors)

@api_view(["DELETE"])
def delete_food(request,id):
    data=Food.objects.get(id=id)
    data.delete()
    return Response("Food item deleted")

@api_view(["GET"])
def single_food(request,id):
    data=Food.objects.get(id=id)
    food_serializer=FoodSerializer(data,many=False)
    json_data=food_serializer.data
    return Response(json_data)

@api_view(["PUT"])
def update_food(request,id):
    print(request.data)
    food_obj=Food.objects.get(id=id)
    food_serializer=FoodSerializer(data=request.data,instance=food_obj,partial=True)
    if food_serializer.is_valid():
        food_serializer.save()
        return Response("Food item Updated")
    return Response(food_serializer.errors)

@api_view(["GET"])
def all_categories(request):
    data=Category.objects.all()
    category_serializer=CategorySerializer(data,many=True)
    json_data=category_serializer.data
    return Response(json_data)

@api_view(["POST"])
def add_category(request):
    print(request.data)
    category_serializer=CategorySerializer(data=request.data)
    if category_serializer.is_vaid():
        category_serializer.save()
        return Response("New category added")
    return Response(category_serializer.errors)

@api_view(["PUT"])
def update_category(request,id):
    print(request.data)
    category_obj=Category.objects.get(id=id)
    category_serializer=CategorySerializer(data=request.data,instance=category_obj,partial=True)
    if category_serializer.is_vaid():
        category_serializer.save()
        return Response("Category Updated")
    return Response(category_serializer.errors)

@api_view(["DELETE"])
def delete_category(request,id):
    data=Category.objects.get(id=id)
    data.delete()
    return Response("Category deleted")


@api_view(["GET"])
def foods_by_category(request,category_id):
    category_obj=Category.objects.filter(category=category_id)
    category_serializer=FoodSerializer(data=category_obj)
    json_data=category_serializer.data
    return Response(json_data)






