from django.db import models

# Create your models here.
class Rule(models.Model):
    name = models.CharField(max_length=255, blank = False, unique = True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

class Category(models.Model):
    name = models.CharField(max_length=255, blank = False)
    slug = models.SlugField(max_length = 2,blank = False, unique = True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f'/{self.slug}/ - {self.name}'

    class Meta:
        verbose_name = 'Category'
        verbose_name_plural = 'Categories'