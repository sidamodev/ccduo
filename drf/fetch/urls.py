from django.urls import path
from . import views

app_name = "fetch"

urlpatterns = [
    path("genres/", views.GenreLoad),
    path("movies/", views.MovieLoad),
    path("images/", views.ImageLoad),
]
