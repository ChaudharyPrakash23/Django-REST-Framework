from django.shortcuts import render
from rest_framework.decorators import api_view,permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated,AllowAny

# public view accessible without authentication

@api_view(['GET'])
@permission_classes([AllowAny])

def public_view(request):
    return Response({"message":"This is public view accessible to everyone"})

# private view accessible only for authenticated users
@api_view(["GET"])
@permission_classes([IsAuthenticated])
def private_view(request):
    return Response({"message":f"Hello , {request.user.username}. This is private view accessible only to authenticated users"})