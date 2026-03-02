from rest_framework import serializers
from .models import *

class AuthorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Author
        fields = ['id', 'name', 'email']

class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = ['id', 'post', 'author_name', 'text']

class PostSerializer(serializers.ModelSerializer):
    # author = AuthorSerializer(read_only=True)
    # ეს რომ მექნა მერე post - ის დროს არ დამამატებინებდა ავტორს, მარა იყოს ასე თუ რამე :)

    class Meta:
        model = Post
        fields = ['id', 'author', 'title', 'content']

    def validate_title(self, value):
        if not value.strip():
            raise serializers.ValidationError("title is empty bro :(")
        return value