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
    photo = models.ImageField(upload_to='photos', blank = True, null = True)
    thread = models.ForeignKey('Thread', on_delete=models.CASCADE, related_name = 'posts')
    created_at = models.DateTimeField(auto_now_add=True)
    answer_to = models.ForeignKey('Post', on_delete=models.CASCADE, related_name = 'answers', null = True)

    class Meta:
        ordering = ['created_at']

    def render_to_text(self):
        result = f'{self.created_at.strftime("%d.%m.%Y %H:%M:%S")}, № {self.id}\n'
        if self.answer_to:
            result += f'\n>> {self.answer_to.id}\n\n'
        result += self.text
        if self.answers.all().exists():
            result += '\n\n'
            for i in self.answers.all():
                result += f'<< {i.id} '
            result += '\n\n'
        return result