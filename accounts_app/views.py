from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect

def login_view(request):
    if request.method == "POST":
        phone = request.POST["phone"]
        password = request.POST["password"]
        user = authenticate(request, username=phone, password=password)
        if user:
            login(request, user)
            return redirect("home")
    return render(request, "login.html")
