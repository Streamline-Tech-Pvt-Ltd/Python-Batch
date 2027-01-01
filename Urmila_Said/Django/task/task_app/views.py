from datetime import datetime

from django.http import HttpResponse,request
from django.shortcuts import render
import requests

# Create your views here.

def display_message(request):
    message = "Hello, Welcome At Streamline Tech !"
    return HttpResponse(message)

def Home(request):
    context = { 'name': 'Urmila', 'age': 25}
    return render(request, 'home.html', context)


def date(request):
    data = datetime.now()
    template_file = 'date.html'
    context = {"current_date": data}
    return render(request, template_file, context)

def calculator(request):

    if request.method == 'GET':
        if request.GET.get('message') == 'add':
            a = int(request.GET.get('a'))
            b = int(request.GET.get('b'))
            message = a + b

        elif request.GET.get('message') == 'sub':
            a = int(request.GET.get('a'))
            b = int(request.GET.get('b'))
            message = a - b

        elif request.GET.get('message') =='mul':
            a = int(request.GET.get('a'))
            b = int(request.GET.get('b'))
            message = a * b

        elif request.GET.get('message') == 'div':
            a = int(request.GET.get('a'))
            b = int(request.GET.get('b'))
            message = a / b

        else:
            return HttpResponse("Invalid operation")

    return HttpResponse(f"The Result Is: {message}")

def ifdemo(request):
    Data = {
        'id': 101,
        'name': 'Urmila',
        'age':21,
        'mob_no': 9876543210,
        'is_user': True
    }

    templatefilename = 'ifdemo.html'
    dict1 ={'data': Data}
    return render(request,templatefilename,dict1)

def fordemo(request):
    products = [
        {'id': 101, 'Product_Name': 'shirt', 'price': 500, 'quantity': 1},
        {'id': 102, 'Product_Name': 'pants', 'price': 1000, 'quantity': 2},
        {'id': 103, 'Product_Name': 'Hat', 'price': 500, 'quantity': 3},
        {'id': 104, 'Product_Name': 'shirt', 'price': 700, 'quantity': 1},
        {'id': 105, 'Product_Name': 'Formal Shirt', 'price': 1500, 'quantity': 4},
    ]

    templatefilename = 'fordemo.html'
    dict1 = {'products': products}

    return render(request, templatefilename, dict1)

def CallRestAPI(request):
    url = "https://fakestoreapi.com/users/"
    response = requests.get(url)
    return response

def user_Data(request):
    templatefile = 'user_data.html'
    response = CallRestAPI(request)
    dict = {'users':response.json()}
    return render(request,templatefile,dict)


def user_data1(request):
    templatefile = 'user_data1.html'
    response = CallRestAPI(request)
    users = response.json()

    for user in users:
        user['image'] = f"https://i.pravatar.cc/150?img={user['id']}"

    dict = {'users': users}
    return render(request, templatefile, dict)



def CallRestAPI2(userid):
    BASE_URL = 'https://fakestoreapi.com'
    response =requests.get(f"{BASE_URL}/users/{userid}")
    return(response)


def Load_users(request):
    if request.method == "POST":
        counter = int(request.POST.get('useridcounter') or 1)
        if request.POST.get("btnNext"):
            counter += 1
            if counter >= 11:
                counter = 1

        elif request.POST.get("btnPrevious"):
            counter -= 1
            if counter <= 0:
                counter = 1
    else:
        counter = 1
    templateFileName = 'load_user.html'
    response = CallRestAPI2(counter)
    image = 'https://i.pravatar.cc'
    context = {"user": response.json(), "image": image}
    return render(request, templateFileName, context)



from django.shortcuts import redirect, render
from intern_app.forms import InternForm
from intern_app.models import Intern

# Create your views here.
def intern_list(request):
    if request.method == 'POST':
        form = InternForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/')
    else:
        form = InternForm()
    interns = Intern.objects.all()
    
        
    return render(request, 'intern_list.html', {'form': form,'interns': interns})

