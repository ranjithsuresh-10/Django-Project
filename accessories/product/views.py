from django.shortcuts import render, redirect
from django.views import View
from product.forms import ProductsForms
from product.models import Products
from django.db.models import Q
# Create your views here.


class Home(View):
    def get(self, request):
        p = Products.objects.all()
        context = {'pro': p}
        return render(request, 'home.html', context)


class Addproduct(View):
    def post(self,request):
        form_instance=ProductsForms(request.POST,request.FILES)
        if form_instance.is_valid():
            form_instance.save()
            return redirect('product:home')
        else:
            return render(request,'home.html',)
    def get(self,request):
        form_instance=ProductsForms()
        context={'form':form_instance}
        return render(request,'addproduct.html',context)


class Showdetails(View):
    def get(self,request,i):
        if request.method == "GET":
            b =Products.objects.get(id=i)
            context = {'details': b}
            return render(request, 'productdetails.html', context)

class Search(View):
    def get(self,request):
        query=request.GET['q']
        # print(query)
        if query:
            b=Products.objects.filter(Q(title__icontains=query)|Q(brand__icontains=query)|Q(price__icontains=query))
            context={'product':b}
            return render(request,'search.html',context)