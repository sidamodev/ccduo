from .models import Category, Article, Comment
from rest_framework import serializers
from django.contrib.auth import get_user_model

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'
        

    
class ArticleListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Article
        fields = '__all__'
    nickname = serializers.ReadOnlyField(source='user.nickname', read_only=True)
    category = serializers.ReadOnlyField(source='category.name')
    # created_at = serializers.ReadOnlyField(source='created_at.strftime("%Y년 %m월 %d일")' ,read_only=True)
        
class ArticleCommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = '__all__'
        read_only_fields = ('user','article',)
    user = serializers.ReadOnlyField(source='user.username', read_only=True)
    article_title = serializers.ReadOnlyField(source='article.title')
        
class ArticleDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Article
        fields = '__all__'
        read_only_fields = ('user',)
        
    user = serializers.ReadOnlyField(source='user.username')
    category = serializers.ReadOnlyField(source='category.name')
    like_users = serializers.ReadOnlyField(source='like_users.count', read_only=True)
    comment_set = ArticleCommentSerializer(many=True, read_only=True)

class ArticleCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Article
        fields = '__all__'
        read_only_fields = ('user',)
    # category = serializers.ReadOnlyField(source='category.name')
    like_users = serializers.ReadOnlyField(source='like_users.count', read_only=True)
    comment_set = ArticleCommentSerializer(many=True, read_only=True)
    
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = get_user_model()
        fields = '__all__'
    article_set = ArticleDetailSerializer(many=True, read_only=True)
    comment_set = ArticleCommentSerializer(many=True, read_only=True)