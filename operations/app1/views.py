from django.shortcuts import render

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

def fact(request):
    if(request.method=="POST"):
        print(request.POST)
        s=1
        n3=int(request.POST['n3'])
        for i in range(1,n3*1):
           s=s*i
        context={'result':s}
        return render(request,'fact.html',context)
    if(request.method=="GET"):
        return render(request,'fact.html')

def BMI(request):
    if(request.method=="POST"):
        print(request.POST)
        h=int(request.POST['h'])
        w=int(request.POST['w'])
        s=w/h*2
        context={'result':s}
        return render(request, 'bmi.html', context)
    if (request.method == "GET"):
            return render(request, 'bmi.html')

