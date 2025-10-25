from django.urls import path

from forum.views import CategoryThreads, CreateThread

app_name = 'forum'

urlpatterns = [
    path('<slug:slug>/', CategoryThreads.as_view(), name = 'category'),
    path('<slug:slug>/create/', CreateThread.as_view(), name = 'create_thread')
]