from django.contrib import admin
from django.urls import path, include
from . import views

app_name = "movies"

urlpatterns = [
    path("", views.movie_list),
    path("latest/", views.movie_list_latest),
    path("genre/<int:genre_pk>/", views.movie_list_genre),
    path("<int:movie_pk>/", views.movie_detail),
    path("<int:movie_pk>/comment/", views.comment),
    path("<int:movie_pk>/comment/<int:comment_pk>/", views.comment_delete_modify),
    path("<int:movie_pk>/comment/<int:comment_pk>/like/", views.comment_like),
    path("search/<str:word>/", views.search_movie),
    path("genres/", views.genre_list),
    path("random/", views.random_list),
    path("recommend/", views.gpt_recommend),
    path("tmdb/search/", views.tmdb_search),
]
