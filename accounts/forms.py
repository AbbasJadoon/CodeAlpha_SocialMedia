from django import forms
from .models import Profile

class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = [
            "profile_picture",
            "bio",
            "location",
            "website"
        ]

        widgets = {
            "bio": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 4
            }),
            "location": forms.TextInput(attrs={
                "class": "form-control"
            }),
            "website": forms.URLInput(attrs={
                "class": "form-control"
            }),
        }