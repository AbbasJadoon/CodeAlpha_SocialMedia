from django import forms
from .models import Post, Comment
 

class PostForm(forms.ModelForm):
    """Form for creating and editing Post instances."""

    class Meta:
        model = Post
        fields = ["content"]

        widgets = {
            "content": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 4,
                    "placeholder": "What's on your mind?"
                }
            )
        }
class CommentForm(forms.ModelForm):

    class Meta:
        model = Comment
        fields = ["text"]

        widgets = {
            "text": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Write a comment..."
                }
            )
        }