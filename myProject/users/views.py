from django.shortcuts import render,redirect    
from django.contrib.auth.forms import UserCreationForm , AuthenticationForm
from django.contrib.auth import login,logout
# # Create your views here.

def registerView(req):
    if req.method == "POST":
        print("POST request received")  # debug
        form = UserCreationForm(req.POST)
        if form.is_valid():
            print("Form is valid")  # debug
            login(req, form.save())
            return redirect("students:stds")
        else:
            print("Form errors:", form.errors)  # debug
    else:
        form = UserCreationForm()
    return render(req, "register.html", {"form": form})
def loginView(req):
    if req.method == "POST":
        form = AuthenticationForm(data = req.POST)
        if form.is_valid():
            login(req,form.get_user())
            return redirect("students:stds")
    else:
        form = AuthenticationForm()    
    return render(req,'login.html',{"form":form})

def logoutView(req):
    if req.method == "POST":
        logout(req)
        return redirect("users:login")