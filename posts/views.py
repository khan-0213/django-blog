from django.shortcuts import render
# Create your views here.


def post_list(request):
    return render(request, 'posts/post_list.html')

def about(request):
    return render(request, 'posts/about.html')

def contact(request):
    context = {
        'name':'Zavqiddin',
        'manzil':'Jizzax'
    }
    return render(request, 'posts/contact.html', context)

