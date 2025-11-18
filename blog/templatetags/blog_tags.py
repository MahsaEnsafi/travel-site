from django import template
from blog.models import Post,Category,Comments
register=template.Library()

@register.inclusion_tag('blog/blog-popularposts.html')
def popularposts():
    posts=Post.objects.filter(status=1).order_by("published_date")
    return {"posts":posts}

@register.inclusion_tag('blog/blog-categories.html')
def postscategories():
    categories=Category.objects.all()
    posts=Post.objects.filter(status=1)
    cats_dict={}
    for name in categories:
        cats_dict[name]=posts.filter(category=name).count()
    return {"categories":cats_dict}

@register.simple_tag(name='comments_count')
def func(id):
    comnt_count=Comments.objects.filter(post=id,approved=True).count()
    return comnt_count
