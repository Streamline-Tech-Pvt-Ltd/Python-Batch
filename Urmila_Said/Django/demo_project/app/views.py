from django.http import HttpResponse
from django.shortcuts import render

from django.contrib import messages
from django.db.models import Q
from django.shortcuts import render
from crud_app.models import Intern

from django.db import models
# Create your views here.

def display_message(request):
    message = "Hello, Join us for a Django tutorial!"
    return HttpResponse(message)

def Home(request):
    context = { 'name': 'Urmila', 'age': 21}
    return render(request, 'home.html', context)




# Create your views here.

def index(request):
    interns = Intern.objects.all()
    
    if request.method == "POST":
        if 'add' in request.POST:
            name = request.POST.get("name")
            email = request.POST.get("email")
            phone = request.POST.get("phone")
            department = request.POST.get("department")
            Intern.objects.create(name=name,email=email,phone=phone,department=department)
            messages.success(request, "Intern added successfully!")
            
        elif 'update' in request.POST:
            intern_id = request.POST.get("intern_id")
            name = request.POST.get("name")
            email = request.POST.get("email")
            phone = request.POST.get("phone")
            department = request.POST.get("department")
            Intern.objects.filter(id=intern_id).update( name=name,email=email, phone=phone,department=department)
            
            messages.success(request, "Intern updated successfully!")
            
        elif 'delete' in request.POST:
            intern_id = request.POST.get("intern_id")
            Intern.objects.filter(id=intern_id).delete()
            messages.success(request, "Intern deleted successfully!")
            
        elif 'search' in request.POST:
            query = request.POST.get("search_query")         # anu
            interns = Intern.objects.filter(Q(name__icontains=query) | Q(email__icontains=query) | Q(phone__icontains=query) | Q(department__icontains=query))
            
    context = {'interns':interns}
    return render(request,"index.html",context=context)