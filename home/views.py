from django.shortcuts import render
from django.views.generic import TemplateView

from home.models import Rule, Category


# Create your views here.
class Home(TemplateView):
    template_name = 'home/index.html'
    extra_context = {
        'rules': Rule.objects.all(),
        'categories': Category.objects.all(),
    }