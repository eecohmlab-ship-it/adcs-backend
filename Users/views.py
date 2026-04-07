from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from rest_framework.response import Response
from .models import Student
from .serializer import StudentSerializer, RegisterSerializer
from rest_framework.decorators import api_view

# Create your views here.

@api_view(['GET', 'POST', 'PUT'])
def student_list(request):
    if request.method == 'GET':
        students = Student.objects.all()
        serializer = StudentSerializer(students, many=True)
        return Response(serializer.data)

    if request.method == 'POST':
        serializer = StudentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"Created"}, 201)
    else:
        return Response({"Put method was called"})

@api_view(['POST'])
def register(request):
    serializer = RegisterSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({'message':'User Created'})
    return Response(serializer.errors)


@api_view(['POST'])
def login(request):
    email = request.data.get("email")
    password = request.data.get("password")

    user = authenticate(username=email, password=password)
    if user:
        return Response({'message': 'Login Sucessful'})
    return Response({'error': 'Invalid Credentials'}, 400)