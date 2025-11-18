from django import template
from blog.models import Post,Category
from django.utils import timezone

register=template.Library()

@register.inclusion_tag('main/main-latestposts.html')
def latestposts(count=6):
    posts=(Post.objects
        .filter(status=1, published_date__lte=timezone.now())
        .order_by("-published_date")[:count]
    )
    return {'posts':posts}