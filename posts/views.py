from django.shortcuts import render, redirect, get_object_or_404
from .models import Post, Comment
from .forms import PostForm, CommentForm
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.http import Http404
from django.db.models import Q
# Create your views here.




def post_list(request):
    if request.user.is_authenticated:
        post_list = Post.objects.filter(
            Q(is_published=True) | Q(author=request.user)
        )
    else:
        post_list = Post.objects.filter(is_published=True)


    context = {
        'post_list':post_list
    }

    return render(request, 'posts/post_list.html', context)

def post_detail(request, slug):
    post = get_object_or_404(Post, slug=slug)
    if not post.is_published and post.author != request.user:
        raise Http404

    if request.method == 'POST':
        if not request.user.is_authenticated:
            return redirect('login')
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = post
            comment.author = request.user
            comment.save()
            return redirect('post_detail', slug=post.slug)
    else:
        form = CommentForm()

    context = {
        'post':post,
        'form':form,
        'comments':post.comments.all()
    }

    return render(request, 'posts/post_detail.html', context)

@login_required
def post_create(request):
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            return redirect('post_list')
    else:
        form = PostForm()

    context = {
        'form':form
    }

    return render(request, 'posts/post_form.html', context)
@login_required
def post_edit(request, slug):
    post = get_object_or_404(Post, slug=slug)
    if post.author != request.user:
        raise PermissionDenied
    if request.method == 'POST':
        form = PostForm(request.POST, instance=post)
        if form.is_valid():
            form.save()
            return redirect('post_detail', slug=post.slug)
    else:
        form = PostForm(instance=post)

    context = {
        'post':post,
        'form':form
    }

    return render(request, 'posts/post_form.html', context)

@login_required
def post_delete(request, slug):
    post = get_object_or_404(Post, slug=slug)
    if post.author != request.user:
        raise PermissionDenied
    if request.method == 'POST':
        post.delete()
        return redirect('post_list')

    context = {
        'post':post
    }

    return render(request, 'posts/post_delete.html', context)


def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()

    context = {
        'form':form
    }

    return render(request, 'registration/register.html', context)




def about(request):
    return render(request, 'posts/about.html')

def contact(request):
    context = {
        'name':'Zavqiddin',
        'manzil':'Jizzax'
    }
    return render(request, 'posts/contact.html', context)