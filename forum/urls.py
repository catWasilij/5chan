from django.urls import path

from forum.views import CategoryThreads, CreateThread, ViewThread, CreatePost

app_name = 'forum'

urlpatterns = [
    path('<slug:slug>/', CategoryThreads.as_view(), name = 'category'),
    path('<slug:slug>/create/', CreateThread.as_view(), name = 'create_thread'),
    path('<slug:slug>/thread/<int:pk>/', ViewThread.as_view(), name = 'view_thread'),
    path('<slug:slug>/thread/<int:pk>/create', CreatePost.as_view(), name = 'create_post')
]