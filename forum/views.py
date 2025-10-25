from django.http import HttpResponse
from django.shortcuts import render, redirect
from django.views import View
from django.views.generic import ListView

from forum.forms import ThreadForm, PostForm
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
            if 'photo' in request.FILES:
                post.photo = request.FILES['photo']
            post.save()
            thread.head_post = post
            thread.save()
            return redirect('forum:category', slug = kwargs['slug'])
        return HttpResponse('Fuck you')

class ViewThread(ListView):
    model = Post
    template_name = 'forum/thread.html'
    context_object_name = 'posts'

    def get_queryset(self):
        return Post.objects.filter(thread__pk=self.kwargs['pk'])

    def get_context_data(self):
        return {
            'posts': self.get_queryset(),
            'thread': Thread.objects.get(pk=self.kwargs['pk']),
            'slug': self.kwargs['slug'],
            'form': PostForm(),
            'pk': self.kwargs['pk'],
        }

class CreatePost(View):
    def get(self, request, **kwargs):
        return render(request, 'forum/create_post.html', {
            'form': PostForm(),
            'post': Post.objects.get(pk = request.GET['post']),
            'thread': Thread.objects.get(pk = kwargs['pk']),
            'slug': kwargs['slug'],
            'pk': kwargs['pk'],
        })
    def post(self, request, **kwargs):
        form = PostForm(request.POST)
        if form.is_valid():
            post = Post(text=form.cleaned_data['text'])
            post.thread = Thread.objects.get(pk=kwargs['pk'])
            if 'post' in request.GET:
                post.answer_to = Post.objects.get(pk=request.GET['post'])
            if 'photo' in request.FILES:
                post.photo = request.FILES['photo']
            print(form.cleaned_data)
            post.save()
            return redirect('forum:view_thread', slug=kwargs['slug'], pk=kwargs['pk'])
        return HttpResponse('Fuck you')