from rest_framework import serializers
from app_blog.models import Post


class PostSerializer(serializers.ModelSerializer):
    class Meta:
        fields = (
            "id",
            "author",
            "title",
            "body",
            "created_at",
            "status",
            "slug",
        )
        model = Post