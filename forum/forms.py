from django import forms

from forum.models import Thread, Post


class ThreadForm(forms.ModelForm):
    text = forms.CharField(widget = forms.Textarea)
    photo = forms.ImageField(required = False)

    class Meta:
        model = Thread
        fields = ['title']

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['text', 'photo']