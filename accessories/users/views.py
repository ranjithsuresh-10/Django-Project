from django.shortcuts import render,redirect
from django.views import View
# Create your views here.
class Register(View):
    def get(self,request):
        return render(request,'register.html')
class Userlogin(View):
    def get(self,request):
        return render(request,'login.html')
class Userlogout(View):
    def get(self,request):
        return redirect('product:home')
