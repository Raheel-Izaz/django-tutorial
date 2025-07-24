from django.shortcuts import render
from .models import Student

# Create your views here.


def studentsList(req):
    stds = Student.objects.all()
    return render(req, "students_list.html", {"students": stds})
