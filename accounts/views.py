from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404
from .models import Follow
from .forms import ProfileForm
from .models import Profile
from posts.models import Post

def register(request):
    """Register a new user and log them in."""
    if request.method == "POST":
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("/")

    else:
        form = UserCreationForm()

    return render(request, "register.html", {"form": form})


def user_login(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            login(request, form.get_user())
            return redirect("/")

    else:
        form = AuthenticationForm()

    return render(request, "login.html", {"form": form})


def user_logout(request):
    logout(request)
    return redirect("/")

@login_required
def follow_user(request, user_id):

    target_user = get_object_or_404(User, id=user_id)

    if target_user != request.user:

        follow = Follow.objects.filter(
            follower=request.user,
            following=target_user
        )

        if follow.exists():
            follow.delete()
        else:
            Follow.objects.create(
                follower=request.user,
                following=target_user
            )

    return redirect("/")
@login_required
def profile(request):

    profile = request.user.profile

    posts = Post.objects.filter(
        user=request.user
    ).order_by("-created_at")

    return render(request, "profile.html", {
        "profile": profile,
        "posts": posts
    })


@login_required
def edit_profile(request):

    profile = request.user.profile

    if request.method == "POST":

        form = ProfileForm(
            request.POST,
            request.FILES,
            instance=profile
        )

        if form.is_valid():
            form.save()
            return redirect("/profile/")

    else:

        form = ProfileForm(instance=profile)

    return render(request,
                  "edit_profile.html",
                  {"form": form})