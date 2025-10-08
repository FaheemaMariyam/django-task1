from django.views import View
from django.shortcuts import render

from django.http import HttpResponse
from .models import Departments,Tutors
from .forms import BookingForm
studentslist = [
    {"id": 1, "name": "Alice", "age": 20},
    {"id": 2, "name": "Bob", "age": 22},
    {"id": 3, "name": "Charlie", "age": 21},
]
class HomeView(View):
    def get(self,request):
        return render(request,'index.html')
# def index(request):
#     return render(request,'index.html')
def about(request):
    return render(request,'about.html')
def contact(request):
    return render(request,'contact.html')
def department(request):
    dict_dept={
        'dept':Departments.objects.all()
    }
    return render(request,'department.html',dict_dept)
def tutor(request):
    dict_tutor={
        'tutor':Tutors.objects.all()
    }
    return render(request,'tutor.html',dict_tutor)
def students(request):
    return render(request,'students.html',{'studentslist':studentslist})
def student_details(request,student_id):
    # student=None
    # for s in studentslist:
    #     if s['id']==student_id:
    #         student=s
    #         break
    student=next((s for s in studentslist if s['id']==student_id),None)
    if student is None:
        return HttpResponse("No student found")
    return render(request,'student_details.html',{'student':student})
def booking(request):
    if request.method=="POST":
        form=BookingForm(request.POST)
        if form.is_valid():
            form.save()
    form=BookingForm()
    dict_form={
        'form':form
    }
    return render(request,'booking.html',dict_form)
