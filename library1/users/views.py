from django.shortcuts import render,redirect
from django.views import View
from users.forms import SignupForm, LoginForm
from django.contrib.auth import authenticate, login, logout

# Create your views here.
class Register(View):
    def post(self, request):
        form_instance = SignupForm(request.POST)
        if form_instance.is_valid():
            form_instance.save()
            return redirect('users:login')  # redirect after successful registration
        return render(request, 'register.html', {'form': form_instance})

    def get(self,request):
        form_instance=SignupForm()
        context={'form':form_instance}
        return render(request, 'register.html',context)
class Userlogin(View):
    def post(self, request):
        form_instance = LoginForm(request.POST)
        if form_instance.is_valid():
            u = form_instance.cleaned_data['username']
            p = form_instance.cleaned_data['password']
            user = authenticate(username=u, password=p)
            if user:
                login(request, user)
                return redirect('books:home')
            else:
                print("Invalid user credentials")
                return render(request, 'login.html', {'form': form_instance})
    def get(self, request):
        form_instance = LoginForm()
        return render(request, 'login.html', {'form': form_instance})


class Userlogout(View):
    def get(self,request):
        logout(request)
        return redirect('users:login')