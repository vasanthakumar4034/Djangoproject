from django.shortcuts import render
from vasanth.models import student
from vasanth.forms import StudentModelForm
from django.contrib.auth.decorators import login_required



# Create your views here.
@login_required
def homepage(request):
	return render(request,'index.html')

def logoutuser(request):
	return render(request,'logout.html')



def addstudent(request):
    form=StudentModelForm
    studentform={'form':form}
    if request.method=="POST":
        form=StudentModelForm(request.POST)
        if form.is_valid():
            form.save()
    return render(request,'student/addstudent.html',studentform)

def studentreport(request):
    result=student.objects.all()
    students={'allstudents':result}
    return render(request,'student/studentreport.html',students)

def delstudent(request,id):
    s=student.objects.get(id=id)
    s.delete()
    return studentreport(request)

def updatestudent(request,id):
    s=student.objects.get(id=id)
    form=StudentModelForm(instance=s)
    dict={'form':form}
    if request.method=="POST":
        form=StudentModelForm(request.POST,instance=s)
        if form.is_valid():
            form.save()
    return render(request,'student/update.html',dict)


