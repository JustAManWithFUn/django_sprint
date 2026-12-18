from django.urls import path

from . import views

app_name = 'blog'

urlpatterns = [
    path('', views.IndexView.as_view(), name='index'),
    path('category/<slug:category_slug>/', views.CategoryView.as_view(),
         name='category_posts'),
    # Адрес 'posts/create/' должен быть объявлен раньше 'posts/<post_id>/'.
    path('posts/create/', views.PostCreateView.as_view(),
         name='create_post'),
    path('posts/<int:post_id>/', views.PostDetailView.as_view(),
         name='post_detail'),
    path('posts/<int:post_id>/edit/', views.PostUpdateView.as_view(),
         name='edit_post'),
    path('posts/<int:post_id>/delete/', views.PostDeleteView.as_view(),
         name='delete_post'),
    path('posts/<int:post_id>/comment/', views.add_comment,
         name='add_comment'),
    path('posts/<int:post_id>/edit_comment/<int:comment_id>/',
         views.CommentUpdateView.as_view(), name='edit_comment'),
    path('posts/<int:post_id>/delete_comment/<int:comment_id>/',
         views.CommentDeleteView.as_view(), name='delete_comment'),
    # 'profile/edit/' должен быть объявлен раньше 'profile/<username>/'.
    path('profile/edit/', views.ProfileEditView.as_view(),
         name='edit_profile'),
    path('profile/<str:username>/', views.ProfileView.as_view(),
         name='profile'),
]
