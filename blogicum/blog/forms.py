from django.contrib.auth import get_user_model
from django.forms import ModelForm

from .models import Comment, Post


class PostForm(ModelForm):
    class Meta:
        model = Post
        fields = ('title', 'text', 'pub_date', 'category', 'location',
                  'image')


class CommentForm(ModelForm):
    class Meta:
        model = Comment
        fields = ('text', )


class UserEditForm(ModelForm):
    class Meta:
        model = get_user_model()
        fields = ('first_name', 'last_name', 'username', 'email')
