from django.shortcuts import render
from .models import *

# Create your views here.
def registerMemberView(request):
    if request.method == "POST":
        mem_fname = request.POST.get("member_fname")
        mem_lname = request.POST.get("member_lname")
        mem_username = request.POST.get("member_username")
        mem_email = request.POST.get("member_email")
        mem_phone = request.POST.get("member_phone")
        mem_birth = request.POST.get("member_birth")
        mem_gender = request.POST.get("member_gender")
        mem_password = request.POST.get("member_password")
        mem_occupation = request.POST.get("member_occupation")

        if not mem_fname or not mem_lname or not mem_username or not mem_email or not mem_phone or not mem_birth or not mem_gender or not mem_password:
            return render(request, "index.html")
        if User.objects.filter(email=mem_email).exists():
            return render(request, "index.html", {"error", "Email already exists"})