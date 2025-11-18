from django.shortcuts import render,get_object_or_404
from .models import Post,Comments
from .forms import ConmmentForm
from django.utils import timezone 
from django.core.paginator import Paginator,PageNotAnInteger,EmptyPage
from django.contrib import messages
from django.urls import reverse
from django.http import HttpResponseRedirect

# Create your views here.
def blog_home(request,cat_name:str=None,username:str=None,tag_name:str=None):
    posts = (Post.objects
             .filter(status=1,published_date__lte=timezone.now())
             .order_by('-published_date'))
    if cat_name:
        posts=posts.filter(category__name=cat_name)
    if username:
        posts=posts.filter(author_fk__username=username)
    if tag_name:
        posts=posts.filter(tags__name__in=[tag_name])
    posts=Paginator(posts,2)
    try:
        page_num=request.GET.get('page')
        posts=posts.page(page_num)
    except PageNotAnInteger:
        posts=posts.page(1)
    except EmptyPage:
        posts=posts.page(1)
    context={'posts':posts}
    return render(request,"blog/blog-home.html",context)
#-------------------------------------------------------------------------------

def single_blog(request,id:int):
    if request.method == 'POST':
        form=ConmmentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.add_message(request,messages.SUCCESS,'your comment submitted successfully')
        else:
            messages.add_message(request,messages.ERROR,'your comment did not submit.')
    
    post = get_object_or_404(
            Post,
            id=id,            
            status=1,
            published_date__lte=timezone.now()                     
        )
    if not post.login_require:
        comments=Comments.objects.filter(post=post.id,approved=True).order_by('-created_date')
        prev_post=Post.objects.filter(
                created_date__lt=post.created_date,
                status=1,
                published_date__lte=timezone.now()).order_by('-created_date').first()
            
        next_post=Post.objects.filter(
                created_date__gt=post.created_date,
                status=1,
                published_date__lte=timezone.now()).order_by('created_date').first()
        form=ConmmentForm()
        context={
                'post':post,
                'comments':comments,
                'form':form,
                'prev_post':prev_post,
                'next_post':next_post
                }
        return render(request,"blog/blog-single.html",context)
    else:
       return HttpResponseRedirect(reverse('accounts:login'))
    #---------------------------------------------------------------------------------

def blog_search(request):
    posts=Post.objects.filter(status=1)
    if request.method =='GET':
        posts=posts.filter(content__contains=request.GET.get('s'))
    context={'posts':posts}
    return render(request,"blog/blog-home.html",context)