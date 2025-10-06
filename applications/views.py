from django.shortcuts import render, redirect
from .models import applications

def index(request):
    if request.method == "POST":
        applications.objects.create(
            Name = request.POST.get("Name"),
            date_of_birth = request.POST.get("date-of-birth"),
            religion = request.POST.get("religion"),
            nationality = request.POST.get("nationality"),
            HSC = request.POST.get("HSC"),
            HS_GRAD = request.POST.get("HS-GRAD"),
            major = request.POST.get("major"),
            gradyear = request.POST.get("Gradyear"),
            Email = request.POST.get("Email"),
            telephone = request.POST.get("telephone"),
            socials = request.POST.get("socials"),
            projects = request.POST.get("projects"),
        )
        return redirect("index")
    return render(request, "applications/index.html")
        
        