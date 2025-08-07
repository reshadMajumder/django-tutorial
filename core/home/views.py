from django.shortcuts import render
from django.http import JsonResponse
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view
from .models import Course
# Create your views here.
from .serializers import CourseSerializer

@api_view(['GET'])
def result(request):

    '''
    this function gest result
    takes input 

    '''

    if request.method == 'GET':
        data = {

            "name": "John Smith",  
            "course": {
                "Python ":[
                    "Web Development", 
                    "Data Analysis", 
                    "Automation"
                ]
             
            },
            }
        return Response(data, status=status.HTTP_200_OK)

    


@api_view(['GET', 'POST', 'PUT', 'DELETE'])
def course_list(request, id=None):

    '''
    this function gets a list of courses
    takes input 

    '''

    if request.method == 'GET':
        courses = Course.objects.all()
        data = CourseSerializer(courses, many=True).data
        return Response(data, status=status.HTTP_200_OK)
    



    
    elif request.method == 'POST':
        data = request.data
        serializer = CourseSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        

    elif request.method == 'PUT':
        data = request.data
        try:
            course = Course.objects.get(id=id)
        except Course.DoesNotExist:
            return Response({'error': 'Course not found'}, status=status.HTTP_404_NOT_FOUND)

        serializer = CourseSerializer(course, data=data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



    if request.method == 'DELETE':
    
        course = Course.objects.get(id=id)
        
        course.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)



