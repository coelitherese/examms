from django.shortcuts import render

# Create your views here.
from .models import Student
from .serializers import StudentSerializer

from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response

@api_view(['POST'])
def register_user(request):
    if request.method == 'POST':
        serializer = StudentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
@api_view(['GET'])
def student_list(request):
    users = Student.objects.all()
    serializer = StudentSerializer(users, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)
