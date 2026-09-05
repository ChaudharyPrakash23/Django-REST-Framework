from django.shortcuts import render
from rest_framework.decorators import api_view
from .serializers import AuthorSerialier,BookSerializer
from .models import Book,Author
from rest_framework.response import Response

# Normal Query without optimization
@api_view(['GET'])
def all_books(request):
    books=Book.objects.all() #(N+1) query problem
    serializer=BookSerializer(books,many=True)
    return Response(serializer.data)

# using select_related to optimize foreignKey relationships
@api_view(['GET'])
def select_book(request):
    books=Book.objects.select_related('author').all() #Optimized query    
    serializer=BookSerializer(books,many=True)
    return Response(serializer.data)

# using prefetch_related to optimize reverse foreignkey relationships
@api_view(['GET'])
def prefetch_authors(request):
    authors=Author.objects.prefetch_related('books').all() #Optimized querey
    serializer=AuthorSerialier(authors,many=True)
    return Response(serializer.data)