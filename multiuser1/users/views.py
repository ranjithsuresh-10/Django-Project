from django.http import HttpResponse
from django.shortcuts import render
from django.views import View
from django.shortcuts import render,redirect
from users.forms import SignupForm,LoginForm
from django.contrib import messages
from django.contrib.auth import login,authenticate
from django.core.mail import send_mail
from users.models import CustomUser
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
            u=form_instance.save(commit=False)
            u.is_active=False
            u.save()
            u.generate_otp()
            send_mail(
                "Django Auth OTP",
                u.otp,
                "ranjithsuresh446@gmail.com",
                [u.email],
                fail_silently=False,
            )
            return redirect('otp')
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

class Enterotp(View):
    def post(self,request):
        o=request.POST['o']
        try:
            u=CustomUser.objects.get(otp=o)
            u.is_verified=True
            u.is_active=True
            u.otp=None
            u.save()
            return redirect('login')
        except:
            messages.error(request,'Invaild OTP')
            return redirect('otp')

    def get(self,request):
        return render(request,'otp.html')