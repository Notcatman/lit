from django.urls import path
from . import views

urlpatterns = [
    path('authors/', views.AuthorAPIView.as_view()),
    path('comments/', views.CommentAPIView.as_view()),

    path('posts/', views.PostListCreateView.as_view()),
    path('post/<int:pk>', views.PostDetailView.as_view()),

    path('authors-view/', views.AuthorViewSet.as_view({"get": "list", "post": "create"})),
    path('author-view/<int:pk>/', views.AuthorViewSet.as_view({"get": "retrieve", "put": "update", "patch": "partial_update", "delete": "destroy"})),

    path('posts-view/', views.PostViewSet.as_view({"get": "list", "post": "create"})),
    path('post-view/<int:pk>/', views.PostViewSet.as_view({"get": "retrieve", "put": "update", "patch": "partial_update", "delete": "destroy"})),
    
]
