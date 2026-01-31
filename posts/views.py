from django.shortcuts import render , redirect
from django.db.models import Q 
from .models import Category, Post, Author,Report
from .forms import PostForm

def get_author(user):
    qs = Author.objects.filter(user=user)
    if qs.exists():
        return qs[0]
    return None

def homepage (request):
    categories = Category.objects.all()[0:3]
    featured = Post.objects.filter(featured=True)
    latest = Post.objects.order_by('-timestamp')[0:3]
    context= {
        'object_list': featured,
        'latest': latest,
        'categories':categories,
    }
    return render(request, 'homepage.html',context)

def post (request,slug):
    post = Post.objects.get(slug = slug)
    latest = Post.objects.order_by('-timestamp')[:3]
    context = {
        'post': post,
        'latest': latest,
    }
    return render(request, 'post.html', context)

def about (request):
    return render(request, 'about_page.html')

def search(request):
    queryset = Post.objects.all()
    query = request.GET.get('q')
    if query:
        queryset = queryset.filter(
            Q(title__icontains=query) |
            Q(overview__icontains=query)
        ).distinct()
    context = {
        'object_list': queryset
    }
    return render(request, 'search_bar.html', context)


def postlist (request,slug):
    category = Category.objects.get(slug = slug)
    posts = Post.objects.filter(categories__in=[category])

    context = {
        'posts': posts,
        'category': category,
    }
    return render(request, 'post_list.html', context)

def allposts(request):
    posts = Post.objects.order_by('-timestamp')

    context = {
        'posts': posts,
    }
    return render(request, 'all_posts.html', context)


from django.shortcuts import get_object_or_404, redirect
from django.contrib.auth.decorators import login_required

def report_post(request, slug):
    post = get_object_or_404(Post, slug=slug)
    if not request.user.is_authenticated:
        return redirect('post', slug=slug)
    if request.method == "POST":
        reason = request.POST.get('reason')
        if not Report.objects.filter(post=post, user=request.user).exists():
            Report.objects.create(post=post, user=request.user, reason=reason)
            
        return redirect('post', slug=slug)
    return redirect('post', slug=slug)  




from django.utils.text import slugify 
def create_post(request):
    if request.method == "POST":
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post_instance = form.save(commit=False)
            
            author_obj, _ = Author.objects.get_or_create(user=request.user)
            post_instance.author = author_obj
            
            if not post_instance.slug:
                post_instance.slug = slugify(post_instance.title)
            
            post_instance.save()
            return redirect('homepage')
    else:
        form = PostForm()
    return render(request, 'create_post.html', {'form': form})  