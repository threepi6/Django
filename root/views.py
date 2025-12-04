from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    return HttpResponse('<h1>Hello</h1>')

def aboutus(request):
    return HttpResponse('<h1>0912000200</h1>')
# Create your views here.
