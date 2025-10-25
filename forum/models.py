from django.db import models

# Create your models here.
class Thread(models.Model):
    title = models.CharField(max_length=500, blank = False)
    category = models.ForeignKey('home.Category', on_delete=models.CASCADE, related_name = 'threads')
    head_post = models.ForeignKey('Post', on_delete=models.CASCADE, related_name = 'thread_head', null = True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['-created_at']

class Post(models.Model):
    text = models.TextField(blank = False)
    thread = models.ForeignKey('Thread', on_delete=models.CASCADE, related_name = 'posts')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']