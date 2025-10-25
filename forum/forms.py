from django import forms

from forum.models import Thread


class ThreadForm(forms.ModelForm):
    text = forms.CharField(widget=forms.Textarea)
    class Meta:
        model = Thread
        fields = ['title']