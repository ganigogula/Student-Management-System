from django.shortcuts import render,redirect, get_object_or_404
from .models import Student
from .forms import StudentForm
from django.contrib import messages
from django.db.models import Q

# def add_student(request):
#     if request.method=='POST':
#         form=StudentForm(request.POST)
#         if form.is_valid():
#             form.save()
#             messages.success(request,'Student Added Successfully')
#             return redirect('students:list')
#     else:
#         form=StudentForm()
#     return render(request,'form.html', {'form':form,'title':'Add Student'})

def add_student(request):
    students = Student.objects.all()
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Student Added Successfully')
            return redirect('students:add')
    else:
        form = StudentForm()
    return render(request, 'form.html', {
        'form': form,
        'students': students, 
        'title': 'Add Student'
    })


def edit_student(request,pk):
    s=get_object_or_404(Student,pk=pk)
    if request.method=='POST':
        form=StudentForm(request.POST,instance=s)
        if form.is_valid():
            form.save()
            messages.success(request,'Student Updated Successfully')
            return redirect('students:list')
    else:
        form=StudentForm(instance=s)
    return render(request,'form.html', {'form':form,'title':'Edit Student'})

def delete_student(request,pk):
    s=get_object_or_404(Student,pk=pk)
    if request.method=='POST':
        s.delete()
        messages.success(request,'Student deleted Successfully')
        return redirect('students:list')
    return render(request,'confirm_delete.html',{'s':s})

def list_Students(request):
    q=request.GET.get('q','').strip()
    s=Student.objects.all()
    if q:
        s=s.filter(Q(name__icontains=q)|
        Q(roll_no__icontains=q)|
        Q(course__icontains=q))
    return render(request,'list.html',{'students':s,'q':q})
# Create your views here.