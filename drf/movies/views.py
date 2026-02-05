from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework.views import APIView
import json
import os
import requests
from django.core.paginator import Paginator
from .models import Movie, Genre, MovieComment, MovieImage
from .serializers import (
    MovieCommentSerializer,
    MovieListSerializer,
    MovieDetailSerializer,
    GenreSerializer,
)
from rest_framework import status

@api_view(["GET"])
def movie_list(request):
    options = request.query_params
    order_key = options.get("order", "vote_average")
    genres = [g for g in options.getlist("select") if g]
    if not genres:
        select_raw = options.get("select", "")
        if select_raw:
            genres = [g for g in select_raw.split(",") if g]
    if genres:
        movies = (
            Movie.objects.filter(genre__in=genres)
            .prefetch_related("genre")
            .order_by(f"-{order_key}")
            .distinct()
        )
    else:
        movies = Movie.objects.all().prefetch_related("genre").order_by(f"-{order_key}")
    paged_movies = Paginator(movies, 12)
    try:
        page_number = int(options.get("page", 1))
    except (TypeError, ValueError):
        page_number = 1

    page_obj = paged_movies.get_page(page_number)
    serializer = MovieListSerializer(page_obj, many=True)
    res_data = {
        "body": serializer.data,
        "pageInfo": {
            "total": paged_movies.num_pages,
            "elided_range": paged_movies.get_elided_page_range(
                page_number, on_each_side=2, on_ends=2
            ),
            "current": page_number,
        },
    }
    return Response(res_data, status=status.HTTP_200_OK)


@api_view(["GET"])
def movie_list_latest(request):
    best_movies = (
        Movie.objects.all().prefetch_related("genre").order_by("-vote_average")[:30]
    )
    best = MovieListSerializer(best_movies, many=True)
    new_movies = (
        Movie.objects.all().prefetch_related("genre").order_by("-release_date")[:30]
    )
    new = MovieListSerializer(new_movies, many=True)
    return Response({"new": new.data, "best": best.data}, status=status.HTTP_200_OK)


@api_view(["GET"])
def movie_list_genre(request, genre_pk):
    genre = Genre.objects.get(pk=genre_pk)
    movies = Movie.objects.filter(genre=genre).prefetch_related("genre")
    serializer = MovieListSerializer(movies, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(["GET"])
def movie_detail(request, movie_pk):
    movie = (
        Movie.objects.prefetch_related("genre", "moviecomment_set", "movieimage_set")
        .get(pk=movie_pk)
    )
    serializer = MovieDetailSerializer(movie)
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(["GET", "POST"])
def comment(request, movie_pk):
    movie = Movie.objects.get(pk=movie_pk)
    comments = MovieComment.objects.filter(movie=movie).select_related(
        "user", "movie"
    ).prefetch_related("like_users")

    if request.method == "POST":
        serializer = MovieCommentSerializer(data=request.data)
        if serializer.is_valid(raise_exception=True):
            serializer.save(movie=movie)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
    else:
        serializer = MovieCommentSerializer(comments, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(["GET"])
def genre_list(request):
    genres = Genre.objects.all()
    serializer = GenreSerializer(genres, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(["PUT", "DELETE"])
def comment_delete_modify(request, movie_pk, comment_pk):
    comment = MovieComment.objects.get(pk=comment_pk)
    if request.method == "DELETE":
        comment.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    else:
        MovieCommentSerializer(comment, data=request.data, partial=True)
        return Response(status=status.HTTP_202_ACCEPTED)


@api_view(["POST"])
def comment_like(request, movie_pk, comment_pk):
    comment = MovieComment.objects.get(pk=comment_pk)
    if request.user in comment.like_users.all():
        comment.like_users.remove(request.user)
    else:
        comment.like_users.add(request.user)
    return Response(status=status.HTTP_202_ACCEPTED)


@api_view(["GET"])
def random_list(request):
    movies = Movie.objects.all().prefetch_related("genre").order_by("?")
    serializer = MovieListSerializer(movies, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(["GET"])
def search_movie(request, word):
    movies = Movie.objects.filter(title__contains=word).prefetch_related("genre")
    serializer = MovieListSerializer(movies, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(["POST"])
def gpt_recommend(request):
    selected = request.data.get("selected", [])
    if not isinstance(selected, list) or len(selected) == 0:
        return Response({"detail": "selected must be a non-empty list"}, status=status.HTTP_400_BAD_REQUEST)

    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return Response({"detail": "OPENAI_API_KEY is not configured"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    prompt = (
        f"{selected}와 안곂치고, 비슷한 영화 제목 3개를 "
        '{ "1": "영화1", "2": "영화2", "3": "영화3" } 형식의 JSON으로만 출력해줘.'
    )
    payload = {
        "model": "gpt-3.5-turbo",
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.7,
    }
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }

    try:
        response = requests.post(
            "https://api.openai.com/v1/chat/completions",
            headers=headers,
            json=payload,
            timeout=20,
        )
        response.raise_for_status()
    except requests.RequestException:
        return Response({"detail": "OpenAI request failed"}, status=status.HTTP_502_BAD_GATEWAY)

    data = response.json()
    content = data.get("choices", [{}])[0].get("message", {}).get("content", "").strip()
    if content.startswith("```"):
        content = content.strip("`")
        content = content.replace("json", "", 1).strip()

    try:
        parsed = json.loads(content)
    except json.JSONDecodeError:
        return Response({"detail": "Failed to parse OpenAI response"}, status=status.HTTP_502_BAD_GATEWAY)

    results = [parsed.get("1"), parsed.get("2"), parsed.get("3")]
    results = [r for r in results if r]

    return Response({"results": results}, status=status.HTTP_200_OK)


@api_view(["GET"])
def tmdb_search(request):
    query = request.query_params.get("query", "").strip()
    if not query:
        return Response({"detail": "query is required"}, status=status.HTTP_400_BAD_REQUEST)

    api_key = os.getenv("TMDB_API_KEY")
    if not api_key:
        return Response({"detail": "TMDB_API_KEY is not configured"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    try:
        response = requests.get(
            "https://api.themoviedb.org/3/search/movie",
            params={
                "query": query,
                "include_adult": "false",
                "language": "ko-KR",
                "page": 1,
            },
            headers={"Authorization": f"Bearer {api_key}", "accept": "application/json"},
            timeout=20,
        )
        response.raise_for_status()
    except requests.RequestException:
        return Response({"detail": "TMDB request failed"}, status=status.HTTP_502_BAD_GATEWAY)

    return Response(response.json(), status=status.HTTP_200_OK)
