from django.contrib import admin
from django.urls import path, include
from . import views
app_name = 'community'
urlpatterns = [
  path('', views.article_list),
  path('<int:article_pk>/', views.article_detail),
  path('<int:article_pk>/like/', views.article_like),
  path('<int:article_pk>/visit/', views.article_visit),
  path('<int:article_pk>/comment/', views.comment_create),
  path('<int:article_pk>/comment/<int:comment_pk>/', views.comment_delete_modify),
  path('category/', views.category_list),
  path('user/<int:user_pk>/', views.user_data),
]