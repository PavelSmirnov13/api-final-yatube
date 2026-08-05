from rest_framework import serializers
from rest_framework.relations import SlugRelatedField
from django.contrib.auth import get_user_model

from posts.models import Comment, Post, Group, Follow

User = get_user_model()


class PostSerializer(serializers.ModelSerializer):
    author = SlugRelatedField(slug_field='username', read_only=True)

    class Meta:
        fields = ['id', 'text', 'pub_date', 'author', 'group']
        model = Post


class GroupSerializer(serializers.ModelSerializer):
    class Meta:
        model = Group
        fields = ('id', 'title', 'slug', 'description')


class CommentSerializer(serializers.ModelSerializer):
    author = serializers.SlugRelatedField(
        read_only=True, slug_field='username'
    )

    class Meta:
        fields = ['id', 'text', 'created', 'author', 'post']
        model = Comment
        read_only_fields = ('post',)


class FollowSerializer(serializers.ModelSerializer):
    user = serializers.SlugRelatedField(
        read_only=True,
        slug_field='username'
    )
    following = serializers.SlugRelatedField(
        queryset=User.objects.all(),
        slug_field='username'
    )

    class Meta:
        model = Follow
        fields = ('user', 'following')
        read_only_fields = ('user',)
        # validators = [
        #     serializers.UniqueTogetherValidator(
        #         queryset=Follow.objects.all(),
        #         fields=('user', 'following'),
        #         message='Вы уже подписаны на этого пользователя.'
        #     )
        # ]

    def validate(self, data):
        request = self.context.get('request')
        if not request:
            return data

        following = data.get('following')

        if not following:
            raise serializers.ValidationError(
                'Нужно указать, на кого подписываемся'
            )

        if request.user == following:
            raise serializers.ValidationError(
                'Нельзя подписаться на самого себя.'
            )

        return data
