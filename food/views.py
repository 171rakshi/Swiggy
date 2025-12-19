from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def biriyani(request):
    return HttpResponse('<h1><marquee>Chicken Biriyani</marquee></h1>')

def kabab(request):
    return HttpResponse('<h1>kabab is spicy</h1>')