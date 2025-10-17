from django.shortcuts import render
from details.forms import EmpForm
from details.models import Empdetails

# Create your views here.
def home(request):
    return render(request,"home.html")

def adddetails(request):
    if request.method == "POST":
        form_instance = EmpForm(request.POST, request.FILES)
        if form_instance.is_valid():
            form_instance.save()
            form_instance = EmpForm()
            return render(request, "adddetails.html", {'employee': form_instance})
    if request.method=="GET":
        form_instance = EmpForm()
        context = {'employee': form_instance}
        return render(request, "adddetails.html", context)
def viewdetails(request):
        e= Empdetails.objects.all()
        context = {'employee': e}
        return render(request, 'viewdetails.html', context)