from django.shortcuts import render

# Create your views here.

from django.http import HttpResponse

def home(request):
    return HttpResponse("Bosh sahifa")

def about(request):
    return HttpResponse("Men haqimda")
