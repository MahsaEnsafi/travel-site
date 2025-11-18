from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User
from django.utils.html import strip_tags
from django.utils.text import Truncator
from django.urls import reverse
from taggit.managers import TaggableManager
from django.http import HttpResponse

# Create your models here.
class Category(models.Model):
    name=models.CharField(max_length=255)
    def __str__(self):
        return self.name
    

class Post(models.Model):
    author_fk=models.ForeignKey(User,on_delete=models.SET_NULL,null=True)
    title=models.CharField(max_length=255)
    content=models.TextField()
    counted_views=models.IntegerField(default=0)
    image=models.ImageField(upload_to="blog/",default="blog/default.jpg")
    category=models.ManyToManyField(Category)
    tags=TaggableManager()
    status=models.BooleanField(default=False)
    created_date=models.DateTimeField(default=timezone.now)
    updated_time=models.DateTimeField(auto_now=True)
    published_date=models.DateTimeField(null=True)
    login_require=models.BooleanField(default=False)
    class Meta:
        ordering=['created_date']

    def excerpt(self, words=8, html=False):
        text = self.content or ""
        if html:
            return Truncator(text).words(int(words), html=True, truncate=" …")
        return Truncator(strip_tags(text)).words(int(words), truncate=" …")
    
    def __str__(self):
        return self.title
    
    def get_absolute_url(self):
        return reverse('blog:blog_single',kwargs={'id':self.id})

class Comments(models.Model):
    post=models.ForeignKey(Post,on_delete=models.CASCADE)
    name=models.CharField(max_length=255)
    email=models.EmailField()
    subject=models.CharField(max_length=255,blank=True,null=True)
    message=models.TextField()
    created_date=models.DateTimeField(auto_now_add=True)
    updated_date=models.DateTimeField(auto_now=True)
    approved=models.BooleanField(default=False)
    class Meta:
        ordering=['created_date']
    def __str__(self):
        return self.names