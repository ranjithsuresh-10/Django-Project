from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.

#function based
def Home(request):
    return HttpResponse("Welcome to new Django app")

def index(request):
    return HttpResponse("index page")