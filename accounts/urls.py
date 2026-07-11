from django.urls import path
from . import views
path(
    "follow/<int:user_id>/",
    views.follow_user,
    name="follow_user"
),
path("profile/", views.profile, name="profile"),
path("edit-profile/", views.edit_profile, name="edit_profile"),
urlpatterns = [
    path("register/", views.register, name="register"),
    path("login/", views.user_login, name="login"),
    path("logout/", views.user_logout, name="logout"),
    path("follow/<int:user_id>/", views.follow_user, name="follow_user"),
    path("profile/", views.profile, name="profile"),
    path("edit-profile/", views.edit_profile, name="edit_profile"),
]