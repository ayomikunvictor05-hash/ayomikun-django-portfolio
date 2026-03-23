from django.shortcuts import render
from django.http import HttpResponse, JsonResponse

def index(request):
    #return HttpRequest ('Welcome to Class)
    return HttpResponse('Welcome to class') #get operation


def index(request):
    return render(request, 'index.html')

def about(request):
    return render(request, 'about.html')

def contact(request):
    return render(request, 'contact.html')

def experience(request):
    return render(request, 'experience.html')

def blog(request):
    return render(request, 'blog.html')

# Create your views here.




