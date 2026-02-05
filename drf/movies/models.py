from django.db import models
from django.conf import settings

# Create your models here.


class Genre(models.Model):
    name = models.TextField()

    def __str__(self):
        return self.name


class Movie(models.Model):
    id = models.IntegerField(primary_key=True)
    title = models.TextField(max_length=100)
    genre = models.ManyToManyField(Genre, related_name="what_movies")
    poster_path = models.TextField()
    release_date = models.DateField()
    overview = models.TextField()
    popularity = models.FloatField()
    vote_average = models.FloatField()
    vote_count = models.IntegerField()
    language = models.TextField()
    detail = models.JSONField()


class MovieImage(models.Model):
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE)
    src = models.TextField()


class MovieComment(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    content = models.TextField()
    rate = models.IntegerField()
    like_users = models.ManyToManyField(
        settings.AUTH_USER_MODEL, related_name="like_comments"
    )
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, null=True)
