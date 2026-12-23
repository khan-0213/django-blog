from django.shortcuts import render, redirect, get_object_or_404
from .models import Post
from .forms import PostForm
# Create your views here.




def post_list(request):
    post_list = Post.objects.filter(is_published=True)

    context = {
        'post_list':post_list
    }

    return render(request, 'posts/post_list.html', context)

def post_detail(request, slug):
    post = get_object_or_404(Post, slug=slug, is_published=True)

    context = {
        'post':post
    }

    return render(request, 'posts/post_detail.html', context)


def post_create(request):
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('post_list')
    else:
        form = PostForm()

    context = {
        'form':form
    }

    return render(request, 'posts/post_form.html', context)

def post_edit(request, slug):
    post = get_object_or_404(Post, slug=slug)
    if request.method == 'POST':
        form = PostForm(request.POST, instance=post)
        if form.is_valid():
            form.save()
            return redirect('post_list')
    else:
        form = PostForm(instance=post)

    context = {
        'post':post,
        'form':form
    }

    return render(request, 'posts/post_form.html', context)

def post_delete(request, slug):
    post = get_object_or_404(Post, slug=slug)
    if request.method == 'POST':
        post.delete()
        return redirect('post_list')

    context = {
        'post':post
    }

    return render(request, 'posts/post_delete.html', context)



def about(request):
    return render(request, 'posts/about.html')

def contact(request):
    context = {
        'name':'Zavqiddin',
        'manzil':'Jizzax'
    }
    return render(request, 'posts/contact.html', context)