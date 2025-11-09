# from django.shortcuts import render

# # Create your views here.

# # api/views.py
# from rest_framework import viewsets
# from .models import MyModel
# from .serializers import MyModelSerializer

# class MyModelViewSet(viewsets.ModelViewSet):
#     queryset = MyModel.objects.all()
#     serializer_class = MyModelSerializer





# api/views.py
from django.http import HttpResponse, JsonResponse

def hello(request):
    # return HttpResponse("Hello Pramod")
    return JsonResponse({"message": "Hello Pramod from Django API"})
   





# from django.http import JsonResponse

# def hello_api(request):
#     return JsonResponse({"message": "Hello Pramod from Django API"})
