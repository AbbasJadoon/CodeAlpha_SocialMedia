from django.urls import path
from . import views
path(
    "comment/<int:post_id>/",
    views.add_comment,
    name="add_comment"
),
urlpatterns = [
    path("", views.home, name="home"),
    path("like/<int:post_id>/", views.like_post, name="like_post"),
    path("comment/<int:post_id>/", views.add_comment, name="add_comment"),
]