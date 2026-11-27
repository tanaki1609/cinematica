from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Film
from .serializers import FilmSerializer, FilmDetailSerializer
from rest_framework import status


@api_view(http_method_names=['GET', 'PUT', 'DELETE'])
def film_detail_api_view(request, id):
    try:
        film = Film.objects.get(id=id)
    except Film.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)
    if request.method == 'GET':
        data = FilmDetailSerializer(film, many=False).data
        return Response(data=data)
    elif request.method == 'DELETE':
        film.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    else:
        film.title = request.data.get('title')
        film.description = request.data.get('description')
        film.rating = request.data.get('rating')
        film.release_year = request.data.get('release_year')
        film.is_hit = request.data.get('is_hit')
        film.director_id = request.data.get('director_id')
        film.genres.set(request.data.get('genres'))
        film.save()
        return Response(status=status.HTTP_201_CREATED,
                        data=FilmDetailSerializer(film).data)


@api_view(http_method_names=['GET', 'POST'])
def film_list_api_view(request):
    if request.method == 'GET':
        # step 1: collect films (QuerySet)
        films = Film.objects.select_related('director').prefetch_related('genres').all()

        # step 2: reformat QuerySet to list of dictionaries (Serializer)
        list_ = FilmSerializer(films, many=True).data

        # step 3: return response
        return Response(
            data=list_  # str, int, list, dict, list(dict)
        )
    elif request.method == 'POST':
        # step 1: Receive data
        title = request.data.get('title')
        description = request.data.get('description')
        release_year = request.data.get('release_year')
        rating = request.data.get('rating')
        is_hit = request.data.get('is_hit')
        director_id = request.data.get('director_id')
        genres = request.data.get('genres')

        # step 2: Create film
        film = Film.objects.create(
            title=title,
            description=description,
            release_year=release_year,
            rating=rating,
            is_hit=is_hit,
            director_id=director_id,
        )
        film.genres.set(genres)

        # step 3: Return response
        return Response(status=status.HTTP_201_CREATED,
                        data=FilmDetailSerializer(film).data)
