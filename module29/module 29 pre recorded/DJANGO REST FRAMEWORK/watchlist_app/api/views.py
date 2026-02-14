from watchlist_app import models
from . import serializers
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status
from django.shortcuts import get_object_or_404
from rest_framework import generics, viewsets
from rest_framework.permissions import IsAuthenticated
from . import permissions


'''@api_view(['GET'])
def movie_list(request):
    movies = models.MovieList.objects.all()
    #python object k json a convert korbe 
    serializer = serializers.MovieListSerializer(movies, many=True)
    return Response(serializer.data)'''

'''@api_view(['GET', 'POST'])
def movie_list(request):
    if request.method== 'GET':
        movies = models.MovieList.objects.all()
        #python object k json a convert korbe many use kora lagse karon onk gulh movie er nam
        serializer = serializers.MovieListSerializer(movies, many=True)
    elif request.method == 'POST':
        serializer = serializers.MovieListSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.error, status=status.HTTP_404_NOT_FOUND)

    return Response(serializer.data)
# PUT--> update(whole object kei pathate hoy)
# PATCH --> je part ta change krbo just setake pathalai hobe  
@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
def movie_detail(request, pk):
    movie = get_object_or_404(models.MovieList, pk=pk)

    if request.method == "GET":
        serializer = serializers.MovieListSerializer(movie)
        return Response(serializer.data, status=status.HTTP_200_OK)

    elif request.method == 'PUT':
        serializer = serializers.MovieListSerializer(movie, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    elif request.method == 'PATCH':
        serializer = serializers.MovieListSerializer(movie, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        movie.delete()
        return Response({'message': 'Movie deleted successfully'}, status=status.HTTP_204_NO_CONTENT)
        '''
'''        
# 1 list of all movies, Create a new movie
class MovieListCreateView(generics.ListCreateAPIView):
    queryset = models.MovieList.objects.all()
    serializer_class = serializers.MovieListSerializer

# 2 Single movie/update/delete
class MovieDEtailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = models.MovieList.objects.all()
    serializer_class = serializers.MovieListSerializer

# 3 list of all review, Create a new review
class ReviewListCreateView(generics.ListCreateAPIView):
    queryset = models.Reviews.objects.all()
    serializer_class = serializers.ReviewSerializer

# 4 Single review/update/delete
class MovieDEtailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = models.Reviews.objects.all()
    serializer_class = serializers.ReviewSerializer
'''

class MovieListViewSet(viewsets.ModelViewSet):
    # many ot many or reverse foreignkey relation optimization multiple query using prefetch related 
    #movielist er shob gulh reviews k ai queryset a niye ashe 
    queryset = models.MovieList.objects.prefetch_related('reviews')
    serializer_class = serializers.MovieListSerializer

class ReviewViewSet(viewsets.ModelViewSet):
    # one to one or foreignkey relationship jokhn thake tokhn search related akta join kore shob reviews
    #  gulh niye chole ashe 
    queryset = models.Reviews.objects.select_related('movie')
    serializer_class = serializers.ReviewSerializer
    permission_classes = [permissions.IsReviewerOrReadOnly, IsAuthenticated]