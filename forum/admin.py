from django.contrib import admin

from forum.models import Thread, Post


# Register your models here.
@admin.register(Thread)
class ThreadAdmin(admin.ModelAdmin):
    list_display = ['title', 'created_at', 'post_count']
    fields = ['title', 'category']

    @admin.display(description='Posts count')
    def post_count(self, obj):
        return obj.posts.count()

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ['text', 'created_at', 'thread']
    fields = ['text', 'thread']
