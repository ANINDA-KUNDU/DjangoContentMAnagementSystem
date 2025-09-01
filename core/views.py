from django.shortcuts import render, redirect, get_object_or_404
from .models import Post, Category
from .forms import PostForm
from django.contrib import messages
from django.utils.text import slugify
from userprofile.models import Profile
from django.contrib.auth.decorators import login_required

# Create your views here.
@login_required
def home(request):
    posts = Post.objects.all()
    return render(request, 'core/home.html', {'posts': posts})

def detail(request, slug):
    details = get_object_or_404(Post, slug=slug)
    posts = Post.objects.exclude(post_id__exact = details.post_id)[:5]
    profile = Profile.objects.filter(user = request.user).first()
    return render(request, 'core/detail.html', {'details': details, 'posts': posts, 'profile': profile})

@login_required
def all_category(request):
    return render(request, 'core/all_category.html')

def category_detail(request, slug):
    categories = Category.objects.get(slug = slug)
    posts = Post.objects.filter(category = categories)
    return render(request, 'core/category_detail.html', {'categories': categories, 'posts': posts})

@login_required
def create(request):
   
    form = PostForm()
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit = False)
            post.slug = slugify(post.title)
            post.created_by = request.user
            post.save()
            messages.success(request, 'The post has been created')
            return redirect('home')
        else:
            form = PostForm()
            messages.error(request, 'There is error')
    return render(request, 'core/create.html',{'form': form})    

def updatepost(request, slug):
    post = Post.objects.get(slug = slug)
    form = PostForm(instance = post)
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES, instance = post)
        if form.is_valid():
            updatepost = form.save(commit = False)
            updatepost.slug = slugify(updatepost.title)
            updatepost.save()
            messages.success(request, 'Your Edits have been successful.')
            return redirect('detail', slug = post.slug)
        else:
            form = PostForm()
    return render(request, 'core/create.html', {'form': form})

def delete(request, slug):
    post = Post.objects.get(slug = slug)
    post.delete()
    messages.success(request, 'Your Deletion of Post is successful')
    return redirect('home')
