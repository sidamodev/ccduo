
from django.shortcuts import render
import requests
from .models import Category, Article, Comment
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .serializers import ArticleListSerializer, ArticleDetailSerializer, ArticleCommentSerializer, CategorySerializer, ArticleCreateSerializer,UserSerializer
from rest_framework import status
from django.contrib.auth import get_user_model
# Create your views here.


@api_view(['GET', 'POST'])
def article_list(request):
    if request.method == 'GET':
        articles = Article.objects.select_related("user", "category")
        serializer = ArticleListSerializer(articles, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    else:
        serializer = ArticleCreateSerializer(data=request.data)
        if serializer.is_valid(raise_exception=True):
            serializer.save(user=request.user)
            return Response(status=status.HTTP_201_CREATED)

@api_view(['GET', 'DELETE', 'PUT'])
def article_detail(request, article_pk):
    article = Article.objects.select_related("user", "category").prefetch_related(
        "comment_set", "like_users"
    ).get(pk=article_pk)

    if request.method == 'DELETE':
        article.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    elif request.method == 'PUT':
        serializer = ArticleCreateSerializer(article, data=request.data, partial=True)
        if serializer.is_valid(raise_exception=True):
            serializer.save()
            return Response(serializer.data, status=status.HTTP_202_ACCEPTED)
    else:

        article.save()
        serializer = ArticleDetailSerializer(article)
        return Response(serializer.data, status=status.HTTP_200_OK)

    
@api_view(['POST'])
def comment_create(request, article_pk):
    article = Article.objects.get(pk=article_pk)
    serializer = ArticleCommentSerializer(data=request.data)
    if serializer.is_valid(raise_exception=True):
        serializer.save(article=article, user=request.user)
        return Response(serializer.data, status=status.HTTP_201_CREATED)


@api_view(['DELETE', 'PUT'])
def comment_delete_modify(request, article_pk, comment_pk):
    comment = Comment.objects.get(pk=comment_pk)
    if request.method == 'DELETE':
        comment.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    else:
        serializer = ArticleCommentSerializer(comment, data=request.data, partial=True)
        if serializer.is_valid(raise_exception=True):
            serializer.save()
            return Response(serializer.data,status=status.HTTP_202_ACCEPTED)   


@api_view(['GET'])
def category_list(request):
    categories = Category.objects.all()
    serializer = CategorySerializer(categories, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(['GET'])
def user_data(request, user_pk):
    User = get_user_model()
    user = User.objects.prefetch_related("article_set", "comment_set").get(pk=user_pk)
    serializer = UserSerializer(user)
    return Response(serializer.data, status=status.HTTP_200_OK)

   
@api_view(['POST'])
def article_like(request, article_pk):
    article = Article.objects.select_related("user", "category").prefetch_related(
        "comment_set", "like_users"
    ).get(pk=article_pk)
    serializer = ArticleDetailSerializer(article)
    if request.user in article.like_users.all():
        article.like_users.remove(request.user)
    else:
        article.like_users.add(request.user)
        
    return Response(serializer.data, status=status.HTTP_202_ACCEPTED)

 
@api_view(['POST'])
def article_visit(request, article_pk):
    article = Article.objects.select_related("user", "category").prefetch_related(
        "comment_set", "like_users"
    ).get(pk=article_pk)
    article.visit += 1
    article.save()
    serializer = ArticleDetailSerializer(article)
    return Response(serializer.data, status=status.HTTP_202_ACCEPTED)






