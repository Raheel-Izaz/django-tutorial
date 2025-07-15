from django.shortcuts import render

# Create your views here.

def studentsList(req):
    return render(req,'students/students_list.html')