from django.shortcuts import render

def blog(request):
    # Your view logic here
    return render(request, 'blog.html')
