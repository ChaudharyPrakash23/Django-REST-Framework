# from django.shortcuts import render
# from rest_framework.decorators import api_view,permission_classes
# from rest_framework.response import Response
# from rest_framework.permissions import IsAuthenticated,AllowAny

# # public view accessible without authentication

# @api_view(['GET'])
# @permission_classes([AllowAny])

# def public_view(request):
#     return Response({"message":"This is public view accessible to everyone"})

# # private view accessible only for authenticated users
# @api_view(["GET"])
# @permission_classes([IsAuthenticated])
# def private_view(request):
#     return Response({"message":f"Hello , {request.user.username}. This is private view accessible only to authenticated users"})

from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import BlogSerializer
from .models import blog
from rest_framework import status

@api_view(['GET','POST'])
def blog_list(request):
    if request.method=='GET':
        blogs=blog.objects.all()
        serializer=BlogSerializer(blogs,many=True)
        return Response(serializer.data)
    elif request.method=='POST':
        serializer=BlogSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
        