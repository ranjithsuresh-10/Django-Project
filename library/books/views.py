from django.shortcuts import render, redirect
from books.forms import BookForms
from books.models import Book
# Create your views here.
def home(request):
    return render(request,'home.html')

# def addbooks(request):
#     if request.method == "POST":
#         form_instance = BookForms(request.POST,request.FILES)
#         if form_instance.is_valid():
#             form_instance.save()
#             # data = form_instance.cleaned_data
#             # print(data)
#             # t=data['title']
#             # a=data['author']
#             # p=data['price']
#             # pg=data['pages']
#             # l=data['language']
#             # b=Book.objects.create(title=t,author=a,price=p,pages=pg,language=l)
#             # b.save()
#             return redirect('books:viewbooks')
#     if (request.method == "GET"):
#             form_instance=BookForms()
#             context={'form':form_instance}
#             return render(request,'addbooks.html',context)
#
def addbooks(request):
    if request.method == "POST":
        form_instance = BookForms(request.POST, request.FILES)
        if form_instance.is_valid():
            form_instance.save()
            return redirect('books:viewbooks')
        else:
            # Form is invalid — re-render the form with errors
            return render(request, 'addbooks.html', {'form': form_instance})
    else:
        form_instance = BookForms()
        return render(request, 'addbooks.html', {'form': form_instance})


def viewbooks(request):
    b=Book.objects.all()
    context={'books':b}
    return render(request,'viewbooks.html',context)

def viewdetails(request,i):
    if request.method=="GET":
     b=Book.objects.get(id=i)
     context={'book':b}
     return render(request, 'viewdetails.html',context)

def editdetails(request,i):

    if request.method=="POST":
        b=Book.objects.get(id=i)
        form_instance = BookForms(request.POST, request.FILES,instance=b)
        if form_instance.is_valid():
            form_instance.save()
            return redirect('books:viewbooks')

    if request.method=="GET":
        b=Book.objects.get(id=i)
        form_instance=BookForms(instance=b)
        context={'form':form_instance}
        return render(request, 'editdetails.html',context)

def deletedetails(request,i):
    b=Book.objects.get(id=i)
    b.delete()
    return redirect('books:viewbooks')