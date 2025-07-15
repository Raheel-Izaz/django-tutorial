# from django.http import HttpResponse 
from django.shortcuts import render
def home(request):
    # return HttpResponse("Hello, world! This is the home page of my Django project.")
    return render(request,'index.html')
def about(request):
    # return HttpResponse("This is About Page.")
    return render(request , 'about.html')