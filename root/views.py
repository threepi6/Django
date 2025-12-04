from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    context = {
        "name" : "sepehr",
        "family" : "madadi"
    }
    return render(request,'root/index.html', context = context)

def about(request):
    return render(request,'root/about.html')

def contact(request):
    return render(request,'root/contact.html')
# Create your views here.
