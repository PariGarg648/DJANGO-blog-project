from django.urls import path
from .views import ( PostListView , PostDetailView , PostCreateView,PostUpdateView, PostDeleteView,UserPostListView )
from . import views                #That refers to your app’s views.pys

# urlpatterns = [
#     path('', views.home, name='blog-home'),        # a path for blog homepage....views.home is the function we created in views that returns that httpresponse that we are on the blogpage....

#     path('about/', views.about, name='blog-about'),
# ]


urlpatterns = [
    path('', PostListView.as_view(), name='blog-home'),
    path('user/<str:username>', UserPostListView.as_view(), name='user-posts'),
    path('post/<int:pk>/', PostDetailView.as_view(), name='post-detail'),
    path('post/new/', PostCreateView.as_view(), name='post-create'),
    path('post/<int:pk>/update', PostUpdateView.as_view(), name='post-update'),
    path('post/<int:pk>/delete', PostDeleteView.as_view(), name='post-delete'),
    path('about/', views.about, name='blog-about'),
]