from django.shortcuts import render,redirect
from .models import *
# Create your views here.
def home(r):
    std=Student.objects.all()
    return render(r,'home.html',{'std':std})

def addstudent(r):
    if r.method=="POST":
        Student.objects.create(
            name=r.POST.get('name'),
            roll=r.POST.get('roll'),
            department=r.POST.get('department'),
            address=r.POST.get('address'),
            img=r.FILES.get('img')
        )
        return redirect('home')
    return render(r,'addstudent.html')

def updatestudent(r,id):
    std=Student.objects.get(id=id)
    if r.method=="POST":
        std.name=r.POST.get('name')
        std.roll=r.POST.get('roll')
        std.department=r.POST.get('department')
        std.address=r.POST.get('address')
        if r.FILES.get('img'):
            std.img=r.FILES.get('img')
        std.save()
        return redirect('home')
    return render(r,'updatestudent.html',{'std':std})

def studentdelete(r,id):
    Student.objects.get(id=id).delete()
    return redirect('home')
    