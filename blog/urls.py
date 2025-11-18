from django.urls import path
from .views import *

from blog.feeds import LatestEntriesFeed

app_name='blog'

urlpatterns = [
    path("blog/",blog_home,name='blog_home'),
    path("<int:id>",single_blog,name="blog_single"),
    path("category/<str:cat_name>",blog_home,name='category'),
    path("tag/<str:tag_name>",blog_home,name='tag'),
    path("author/<str:username>",blog_home,name= "author"),
    path("search/",blog_search,name='search'),
    path("rss/feed/", LatestEntriesFeed()),
]
