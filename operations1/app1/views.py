from django.shortcuts import render
# from app1.forms import AdditionForm
from app1.forms import BmiForm
# Create your views here.
# def add(request):
#     return render(request,'addition.html')


# def add(request):
#     if(request.method=="POST"):
#         print(request.POST)
#         n1=int(request.POST['n1'])
#         n2=int(request.POST['n2'])
#         s=n1+n2
#         context={'result':s}
#         return render(request,'addition.html',context)
#     if(request.method=="GET"):
#         return render(request,'addition.html')

# def fact(request):
#     if(request.method=="POST"):
#         print(request.POST)
#         s=1
#         n3=int(request.POST['n3'])
#         for i in range(1,n3*1):
#            s=s*i
#         context={'result':s}
#         return render(request,'fact.html',context)
#     if(request.method=="GET"):
#         return render(request,'fact.html')
#
# def BMI(request):
#     if(request.method=="POST"):
#         print(request.POST)
#         h=int(request.POST['h'])
#         w=int(request.POST['w'])
#         s=w/h*2
#         context={'result':s}
#         return render(request, 'bmi.html', context)
#     if (request.method == "GET"):
#             return render(request, 'bmi.html')

# def addition(request):
#
#     if(request.method=="POST"):
#         print(request.POST) #submitted data
#         #create form_instance using submitted data
#         form_instance=AdditionForm(request.POST)
#         #check whether the data is valid
#         if form_instance.is_valid():
#             data=form_instance.cleaned_data
#             print(data)
#             n1=data['num1']
#             n2=data['num2']
#             s=int(n1)+int(n2)
#             context={'result':s,'form':form_instance}
#             return render(request,'addition.html',context)



    # if(request.method=="GET"):
    #     form_instance=AdditionForm()
    #     context={'form':form_instance}
    #     return render(request,'addition.html',context)

def bmi(request):
    if request.method=="POST":
        form_instance=BmiForm(request.POST)
        if form_instance.is_valid():
                data=form_instance.cleaned_data
                print(data)
                h=data['h']
                w=data['w']
                s =w/h*2
                context={'result':s,'form':form_instance}
                return render(request,'bmi.html',context)

    if(request.method=="GET"):
        form_instance=BmiForm()
        context={'form':form_instance}
        return render(request,'bmi.html',context)