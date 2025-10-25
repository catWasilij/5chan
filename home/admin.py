from django.contrib import admin

from home.models import Rule, Category


# Register your models here.
@admin.register(Rule)
class RuleAdmin(admin.ModelAdmin):
    list_display = ['name', 'created_at']
    fields = ['name']

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'thread_count', 'created_at']
    fields = ['name', 'slug']
    @admin.display(description='Threads count')
    def thread_count(self, obj):
        return obj.threads.count()