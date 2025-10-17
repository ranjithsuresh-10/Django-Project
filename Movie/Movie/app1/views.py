from django.shortcuts import render,redirect
from app1.forms import MovieForm
from app1.models import Moivedetails

# Create your views here.
def movielist(request):
    b =Moivedetails.objects.all()
    context = {'form':b}
    return render(request, "movielist.html",context)


def add_movie(request):
    if request.method == "POST":
        form_instance = MovieForm(request.POST, request.FILES)
        if form_instance.is_valid():
            form_instance.save()
        return render(request, "add_movie.html")
    if request.method == "GET":
        form_instance=MovieForm()
        context={'form':form_instance}
        return render(request,"add_movie.html",context)

def viewdetails(request,i):
    if request.method=="GET":
     b=Moivedetails.objects.get(id=i)
     context={'details':b}
     return render(request, 'viewdetails.html',context)

def update(request,i):
        if request.method == "POST":
            b = Moivedetails.objects.get(id=i)
            form_instance = MovieForm(request.POST, request.FILES, instance=b)
            if form_instance.is_valid():
                form_instance.save()
            return render(request, 'viewdetails.html')

        if request.method == "GET":
            b = Moivedetails.objects.get(id=i)
            form_instance = MovieForm(instance=b)
            context = {'form': form_instance}
            return render(request, 'update.html', context)

def deleted(request,i):
        b = Moivedetails.objects.get(id=i)
        b.delete()
        return render(request, "movielist.html")