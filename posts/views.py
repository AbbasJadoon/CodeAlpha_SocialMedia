from .models import Post, Like, Comment
from django.shortcuts import get_object_or_404
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required


from .models import Post
from .forms import PostForm, CommentForm

@login_required
def home(request):

    if request.method == "POST":

        form = PostForm(request.POST)

        if form.is_valid():

            post = form.save(commit=False)

            post.user = request.user

            post.save()

            return redirect("/")

    else:
        form = PostForm()

    posts = Post.objects.all().order_by("-created_at")

    return render(request, "home.html", {
        "form": form,
        "posts": posts
    })

@login_required
def like_post(request, post_id):

    post = get_object_or_404(Post, id=post_id)

    like = Like.objects.filter(
        user=request.user,
        post=post
    )

    if like.exists():
        like.delete()
    else:
        Like.objects.create(
            user=request.user,
            post=post
        )

    return redirect("/")
@login_required
def add_comment(request, post_id):

    post = get_object_or_404(Post, id=post_id)

    if request.method == "POST":

        form = CommentForm(request.POST)

        if form.is_valid():

            comment = form.save(commit=False)

            comment.user = request.user
            comment.post = post

            comment.save()

    return redirect("/")