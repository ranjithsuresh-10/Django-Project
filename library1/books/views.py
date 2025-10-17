from django.shortcuts import render, redirect
from books.forms import BookForms
from books.models import Book
from django.db.models import Q
# Create your views here.


# def home(request):
#     return render(request,'home.html')
from django.views import View


class Home(View):
    def get(self,request):
        return render(request, 'home.html')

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
# def addbooks(request):
#     if request.method == "POST":
#         form_instance = BookForms(request.POST, request.FILES)
#         if form_instance.is_valid():
#             form_instance.save()
#             return redirect('books:viewbooks')
#         else:
#             # Form is invalid — re-render the form with errors
#             return render(request, 'addbooks.html', {'form': form_instance})
#     else:
#         form_instance = BookForms()
#         return render(request, 'addbooks.html', {'form': form_instance})

class Addbooks(View):
    def post(self,request):
        form_instance = BookForms(request.POST, request.FILES)
        if form_instance.is_valid():
            form_instance.save()
            return redirect('books:viewbooks')

    def get(self,request):
        form_instance = BookForms()
        context={'form':form_instance}
        return render(request,'addbooks.html',context)

# def viewbooks(request):
#     b=Book.objects.all()
#     context={'books':b}
#     return render(request,'viewbooks.html',context)

class Viewbooks(View):
    def get(self,request):
        b = Book.objects.all()
        context={'books':b}
        return render(request,'viewbooks.html',context)

# def viewdetails(request,i):
#     if request.method=="GET":
#      b=Book.objects.get(id=i)
#      context={'book':b}
#      return render(request, 'viewdetails.html',context)

class Viewdetails(View):
    def get(self,request,i):
        b = Book.objects.get(id=i)
        context={'book':b}
        return render(request, 'viewdetails.html',context)


# def editdetails(request,i):
#
#     if request.method=="POST":
#         b=Book.objects.get(id=i)
#         form_instance = BookForms(request.POST, request.FILES,instance=b)
#         if form_instance.is_valid():
#             form_instance.save()
#             return redirect('books:viewbooks')
#
#     if request.method=="GET":
#         b=Book.objects.get(id=i)
#         form_instance=BookForms(instance=b)
#         context={'form':form_instance}
#         return render(request, 'editdetails.html',context)

class Editdetails(View):
    def post(self,request,i):
        b = Book.objects.get(id=i)
        form_instance = BookForms(request.POST, request.FILES,instance=b)
        if form_instance.is_valid():
            form_instance.save()
            return redirect('books:viewbooks')
    def get(self,request,i):
        b = Book.objects.get(id=i)
        form_instance=BookForms(instance=b)
        context={'form':form_instance}
        return render(request, 'editdetails.html',context)


# def deletedetails(request,i):
#     b=Book.objects.get(id=i)
#     b.delete()
#     return redirect('books:viewbooks')

class Deletedetails(View):
    def get(self,request,i):
        b = Book.objects.get(id=i)
        b.delete()
        return redirect('books:viewbooks')

class Search(View):
    def get(self,request):
        query=request.GET['q']
        # print(query)
        if query:
            b=Book.objects.filter(Q(author__icontains=query)|Q(title__icontains=query)|Q(price__icontains=query)|Q(language__icontains=query))
            context={'book':b}
            return render(request,'search.html',context)