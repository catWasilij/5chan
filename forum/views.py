from django.http import HttpResponse
from django.shortcuts import render, redirect
from django.views import View
from django.views.generic import ListView

from forum.forms import ThreadForm
from forum.models import Thread, Post
from home.models import Rule, Category


# Create your views here.
class CategoryThreads(ListView):
    model = Thread
    template_name = 'forum/index.html'
    context_object_name = 'threads'

    def get_queryset(self):
        return Thread.objects.filter(category__slug=self.kwargs['slug'])

    def get_context_data(self):
        return {
            'form': ThreadForm(),
            'slug': self.kwargs['slug'],
            'threads': self.get_queryset(),
            'category': Category.objects.get(slug=self.kwargs['slug'])
        }

class CreateThread(View):
    def post(self, request, **kwargs):
        form = ThreadForm(request.POST)
        if form.is_valid():
            thread = Thread(title = form.cleaned_data['title'], category = Category.objects.get(slug = kwargs['slug']))
            thread.save()
            post = Post(text=form.cleaned_data['text'])
            post.thread = thread
            post.save()
            thread.head_post = post
            thread.save()
            return redirect('forum:category', slug = kwargs['slug'])
        return HttpResponse('Fuck you')