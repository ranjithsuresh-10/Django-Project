from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

# #function based
# def first(request):
#     return HttpResponse("Welcome to First page")
#
# def second(request):
#     return HttpResponse("second page")

def first(request):
    context={'name':'Ranjith','age':23}
    return render(request,'first.html',context)
def second(request):
    context={'a':'nothing','b':'nothing'}
    return render(request,'second.html',context)