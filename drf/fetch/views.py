import requests
from django.shortcuts import render
from django.conf import settings
from movies.models import Movie, Genre, MovieImage


# Create your views here.
TMDB_API_KEY = settings.TMDB_API_KEY


def GenreLoad(request):
    print("fetching genres from API")
    test = requests.get(
        "https://api.themoviedb.org/3/genre/movie/list",
        params={"language": "ko-KR"},
        headers={
            "accept": "application/json",
            "Authorization": f"Bearer {TMDB_API_KEY}",
        },
    )
    test_json = test.json()

    chlist = test_json["genres"]

    for i in chlist:

        Genre(
            id=i["id"],
            name=i["name"],
        ).save()


def MovieLoad(request):
    print("fetching movies from API")
    for page in range(1, 101):
        test = requests.get(
            "https://api.themoviedb.org/3/movie/top_rated",
            params={"language": "ko-KR", "page": page},
            headers={
                "accept": "application/json",
                "Authorization": f"Bearer {TMDB_API_KEY}",
            },
        )

        movie_json = test.json()
        chlist = movie_json["results"]

        for i in chlist:
            # fetching movie details from TMDB
            el_detail = requests.get(
                f"https://api.themoviedb.org/3/movie/{i['id']}",
                params={"language": "ko-KR"},
                headers={
                    "accept": "application/json",
                    "Authorization": f"Bearer {TMDB_API_KEY}",
                },
            )

            # movie model
            movie = Movie(
                id=i["id"],
                title=i["title"],
                poster_path=i["poster_path"],
                release_date=i["release_date"],
                overview=i["overview"],
                popularity=i["popularity"],
                vote_average=i["vote_average"],
                vote_count=i["vote_count"],
                language=i["original_language"],
                detail=el_detail.json(),
            )
            movie.save()

            genres = i["genre_ids"]  # [1,24, 10089]
            for genre in genres:
                gen = Genre.objects.get(id=genre)  # 장르 번호 가지는 장르 객체
                gen.what_movies.add(movie.pk)


def ImageLoad(request):
    print("fetching backdrops from API")
    all_movies = Movie.objects.all()
    for movie in all_movies:

        images = requests.get(
            f"https://api.themoviedb.org/3/movie/{movie.id}/images",
            headers={
                "accept": "application/json",
                "Authorization": f"Bearer {TMDB_API_KEY}",
            },
        )
        image_json = images.json()
        image_list = image_json["backdrops"]

        for index, image_obj in enumerate(image_list):
            movie_image = MovieImage(src=image_obj["file_path"], movie=movie)
            movie_image.save()

            if index == 4:
                break
