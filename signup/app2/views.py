from django.shortcuts import render
# from app2.forms import SignupForm
from app2.forms import CalorieForm
# Create your views here.
# def signup(request):
#     if request.method == "POST":
#         form_instance = SignupForm(request.POST)
#         if form_instance.is_valid():
#             data = form_instance.cleaned_data
#             print(data)
#             return render(request, 'signupview.html')
#
#
#
#     if (request.method == "GET"):
#         form_instance=SignupForm()
#         context={'form':form_instance}
#         return render(request,'signupview.html',context)

def calorie(request):
    if request.method == "POST":
        form_instance = CalorieForm(request.POST)
        if form_instance.is_valid():
            data = form_instance.cleaned_data
            print(data)
            w=int(data['weight'])
            h=int(data['height'])
            a=int(data['ages'])
            g=data['gender']
            al=float(data['activity'])
            # print(w,h,a,g,al)
            if g=='male':
                bmr=10*w+6.25*h-5*a+5
            else:
                bmr=10*w+6.25*h-5*a-161
            c=bmr*al
            context={'result':c,'form':form_instance}
            print(bmr)
            return render(request, 'calorie.html',context)



    if (request.method == "GET"):
        form_instance=CalorieForm()
        context={'form':form_instance}
        return render(request,'calorie.html',context)

