from .models import Movie, MovieComment, Genre, MovieImage
from rest_framework import serializers

class MovieListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Movie
        fields = "__all__"
    selected = serializers.ReadOnlyField(default=False)

class MovieCommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = MovieComment
        fields = "__all__"


class MovieDetailSerializer(serializers.ModelSerializer):
    class MovieImageSerializer(serializers.ModelSerializer):
        class Meta:
            model = MovieImage
            fields = ("src",)

    class Meta:
        model = Movie
        fields = "__all__"

    moviecomment_set = MovieCommentSerializer(many=True, read_only=True)
    movieimage_set = MovieImageSerializer(many=True, read_only=True)


class GenreSerializer(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields = "__all__"
