from django.http import HttpResponse
from django.shortcuts import render
from django.views import View
from django.shortcuts import render,redirect
from users.forms import SignupForm,LoginForm
from django.contrib import messages
from django.contrib.auth import login,authenticate

# Create your views here.
class Home(View):
    def get(self,request):
        return render(request,'home.html')
class Register(View):
    def get(self,request):
        form_instance=SignupForm()
        context={'form':form_instance}
        return render(request,'Register.html',context)
    def post(self,request):
        form_instance=SignupForm(request.POST)
        if form_instance.is_valid():
            form_instance.save()
            return redirect('login')
        else:
            print('error')
            return render(request,'register.html',{'form':form_instance})
class Login(View):
    def post(self,request):
        form_instance=LoginForm(request.POST)
        if form_instance.is_valid():
            u=form_instance.cleaned_data['username']
            p=form_instance.cleaned_data['password']
            user=authenticate(username=u,password=p)

            if user and user.is_superuser==True:
                login(request,user)
                return redirect('home')
            elif user and user.role=='student':
                login(request,user)
                return redirect('studenthome')
            elif user and user.role=='teacher':
                login(request,user)
                return redirect('teacherhome')
            else:
                messages.error(request,'invalid user credentials')
                return render(request,'login.html',{'form':form_instance})
    def get(self,request):
        form_instance=LoginForm()
        context={'form':form_instance}
        return render(request, 'login.html',context)
class Logout(View):
    def get(self,request):
        return HttpResponse("Logged out successfully")
class Adminhome(View):
    def get(self, request):
        return render(request, 'adminhome.html')
class Teacherhome(View):
    def get(self, request):
        return render(request, 'teacherhome.html')

class Studenthome(View):
    def get(self, request):
        return render(request, 'studenthome.html')